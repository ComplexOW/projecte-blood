"""Runs the in-game checks, several games at a time. See README.md. Standard library only."""

import argparse
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
# At most this many games run on one machine, counting every clone and every agent.
MAX_GAMES = 3
# Server ticks per second during a long wait. The normal speed is 20.
FAST_RATE = 100
# Waits of this many ticks or more are long.
LONG_WAIT = 40
# Ticks at normal speed after a long wait, so the client catches up.
SETTLE = 4
# A long wait with this note keeps the normal speed, for things that the client does.
REAL_TIME = "real time"
MAX_FPS = 120
# Memory in GB that one game takes, and what stays free for everything else.
GAME_MEMORY = 2.5
SPARE_MEMORY = 1
# Needs an old world and a confirmation by hand. See tests/oldworld/README.md.
MANUAL = {"21_old_items_720p"}
# Seconds a game needs beyond its steps, and again for a restart. Only used to order the first run.
BOOT_GUESS = 16

say_lock = threading.Lock()


def say(text):
    with say_lock:
        print(text, flush=True)


# ---- Game slots shared by the whole machine ----


def try_lock(handle):
    """Locks the file without waiting. The system drops the lock when this process ends."""
    try:
        if os.name == "nt":
            import msvcrt

            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


@contextlib.contextmanager
def game_slot(stop):
    """Waits for one of the machine's game slots and holds it."""
    temp = Path(tempfile.gettempdir())
    told = False
    while not stop.is_set():
        for i in range(MAX_GAMES):
            # A run started by hand takes the first slot with this folder.
            if i == 0 and (temp / "pe-game.lock").is_dir():
                continue
            handle = open(temp / f"pe-game-slot-{i + 1}", "a+b")
            if try_lock(handle):
                try:
                    yield True
                finally:
                    handle.close()
                    # Longer than the others wait between tries, so they get their turn.
                    time.sleep(0.5)
                return
            handle.close()
        if not told:
            say("waiting for a free game slot")
            told = True
        time.sleep(0.2)
    yield False


# ---- Memory ----


def free_memory():
    """Free memory in GB, or None when the system does not tell."""
    if os.name == "nt":
        import ctypes

        class Status(ctypes.Structure):
            _fields_ = [("size", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                (n, ctypes.c_ulonglong) for n in ("total", "free", "tp", "fp", "tv", "fv", "ev")
            ]

        status = Status(size=ctypes.sizeof(Status))
        return status.free / 2**30 if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)) else None
    try:
        text = Path("/proc/meminfo").read_text(encoding="ascii")
        return int(re.search(r"MemAvailable: *(\d+)", text)[1]) / 2**20
    except (OSError, TypeError):
        return None


class MemoryGate:
    """Holds back a further game while memory is short. The first one always starts."""

    def __init__(self):
        self.lock = threading.Lock()
        self.started = []  # Start times of the running games.

    def enter(self, stop):
        told = False
        while not stop.is_set():
            with self.lock:
                now = time.monotonic()
                # A game takes its memory while it starts, so part of it may still be to come.
                coming = sum(max(0, 1 - (now - t) / BOOT_GUESS) for t in self.started)
                free = free_memory()
                if not self.started or free is None or free >= GAME_MEMORY * (1 + coming) + SPARE_MEMORY:
                    self.started.append(now)
                    return now
            if not told:
                say(f"waiting for memory, {free:.1f} GB free")
                told = True
            time.sleep(1)
        return None

    def leave(self, token):
        with self.lock:
            if token in self.started:
                self.started.remove(token)


# ---- Pacing ----


def is_wait(step):
    return step.get("path") == "/wait"


def long_ticks(step):
    """Ticks of a wait that may be shortened, else 0."""
    ticks = step["body"].get("ticks", 0) if is_wait(step) else 0
    return ticks if ticks >= LONG_WAIT and step.get("note") != REAL_TIME else 0


def fast_waits(steps, rate):
    """The indexes of the waits to run fast: the long ones with no key or button held."""
    found, down, hold = set(), set(), 0
    for i, step in enumerate(steps):
        body = step.get("body", {})
        if body.get("type") in ("key", "click"):
            what = body.get("key", body.get("button"))
            if body.get("action") == "down":
                down.add(what)
            elif body.get("action") == "up":
                down.discard(what)
            hold = max(hold, body.get("hold_ticks", 0))
        elif is_wait(step):
            if rate > 20 and long_ticks(step) and not down and hold <= SETTLE:
                found.add(i)
            hold = max(0, hold - body.get("ticks", 0))
    return found


def paced(steps, rate):
    """The same steps with fast long waits.

    Only the server speeds up. The client never runs faster than 20 ticks per second, so short waits
    after an input keep the normal speed.
    """

    def command(text):
        return {"method": "POST", "path": "/act", "body": {"type": "cmd", "text": text}}

    out = []
    fast = fast_waits(steps, rate)
    for i, step in enumerate(steps):
        if i in fast and i - 1 not in fast:
            out.append(command(f"/tick rate {rate}"))
        out.append(step)
        if i in fast and i + 1 not in fast:
            out += [command("/tick rate 20"), {"method": "POST", "path": "/wait", "body": {"ticks": SETTLE}}]
    return out


def guess_seconds(scenario):
    """Rough length of a scenario that has never run."""
    steps = scenario["preamble"] + scenario["steps"] + scenario.get("reload_steps", [])
    long = sum(long_ticks(s) for s in steps)
    short = sum(s["body"].get("ticks", 0) for s in steps if is_wait(s)) - long
    return BOOT_GUESS * (2 if "relaunch" in scenario else 1) + short / 20 + long / FAST_RATE


# ---- Helpers that run next to a game ----


def other_mods(scenario):
    """The mods a scenario needs besides this one."""
    return [mod for mod in scenario["mods"] if mod != "projecte-blood"]


def edit_config(temp, shots, done):
    """Edits the server's config file while 16_config_720p runs. A screenshot marks each moment."""
    edits = [
        ("02_edit_tome.png", {"crafting.craftableTome": "true"}),
        (
            "04_edit_full.png",
            {
                "crafting.fullKleinStars": "true",
                "tooltips.tag": "true",
                "tooltips.statToolTips": "false",
                "cooldown.pedestal.soul": "-1",
            },
        ),
    ]
    for shot, values in edits:
        while not ((shots / shot).is_file() and (shots / shot).stat().st_size):
            if done.wait(0.02):
                return
        path = next(temp.glob("*/marrow-e2e-*/config/projecte-blood.bcfg"))
        text = path.read_bytes().decode("utf-8")
        for key, value in values.items():
            text, n = re.subn(rf"(?m)^({re.escape(key)} *= *)[^\r\n]*", rf"\g<1>{value}", text)
            if n != 1:
                raise RuntimeError(f"no key {key} in {path}")
        path.write_bytes(text.encode("utf-8"))


HELPERS = {"16_config_720p": edit_config}


# ---- One game ----


def run_game(folder, name, scenario, args, stop):
    """Runs one scenario in its own game and returns (passed, seconds, detail)."""
    out = args.out / folder
    shutil.rmtree(out, ignore_errors=True)
    shots = out / "shots"
    shots.mkdir(parents=True)
    # Short on purpose. Saves of the mod fail without an error in paths over Windows' limit of 260.
    temp = Path(tempfile.mkdtemp(prefix="pe-e2e-"))
    for part in ("preamble", "steps", "reload_steps"):
        if part in scenario:
            scenario[part] = paced(scenario[part], args.fast_rate)
    # A hidden game renders thousands of frames per second, which slows down the ones next to it.
    scenario.setdefault("options", {})["maxFps"] = MAX_FPS
    path = out / f"{name}.json"
    path.write_text(json.dumps(scenario, indent=1), encoding="utf-8")
    lib = args.marrow_home / "lib"
    command = [
        "marrow", "mc-driver", "--mc", "26.4.1", "--headless",
        "--clot", str(args.clot), "--scenario", str(path), "--java", str(args.java),
        "--dll", str(lib / args.dll), "--agent-jar", str(lib / "marrow-agent-core.jar"),
        "--out-dir", str(shots), "--timeout-sec", str(args.timeout),
    ]
    for mod in other_mods(scenario):
        command += ["--clot", str(args.mod[mod])]
    env = dict(os.environ, TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp), ALSOFT_DRIVERS="null")
    done, errors = threading.Event(), []

    def helper(work, *work_args):
        try:
            work(*work_args)
        except Exception as error:  # A broken helper fails the scenario below.
            errors.append(f"{work.__name__}: {error}")

    threads = []
    if name in HELPERS:
        threads.append(threading.Thread(target=helper, args=(HELPERS[name], temp, shots, done), daemon=True))
    start = time.monotonic()
    with open(out / "driver.log", "wb") as log:
        game = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
        for thread in threads:
            thread.start()
        try:
            while game.poll() is None:
                if stop.wait(0.1):
                    kill_tree(game)
        finally:
            done.set()
    seconds = time.monotonic() - start
    for thread in threads:
        thread.join(5)
    text = (out / "driver.log").read_text(encoding="utf-8", errors="replace")
    lines = [line for line in text.splitlines() if line.startswith("[mc ")]
    detail = lines[-1] if lines else (text.strip().splitlines() or ["no output"])[-1]
    if stop.is_set():
        detail = "stopped"
    elif errors:
        detail = "; ".join(errors)
    # The driver has already copied the logs of a failed game.
    shutil.rmtree(temp, ignore_errors=True)
    return game.returncode == 0 and not errors and not stop.is_set(), seconds, detail


def kill_tree(process):
    """Stops the driver and the game it started."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
    else:
        process.terminate()
    process.wait()


# ---- Setup ----


def build(args):
    """Compiles the mod. A build without changes takes about a second."""
    start = time.monotonic()
    args.clot.parent.mkdir(parents=True, exist_ok=True)
    command = ["marrow", "fuse", "--compile", ".", "-o", str(args.clot), "--db", str(args.out / "fuse-db")]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        sys.exit(f"build failed\n{result.stdout}{result.stderr}")
    say(f"built in {time.monotonic() - start:.0f} s")


def find_java():
    """The JDK 25 to run the game with: JAVA_HOME, or the java on PATH."""
    names = ["javaw.exe", "java"] if os.name == "nt" else ["java"]
    if home := os.environ.get("JAVA_HOME"):
        for name in names:
            if (path := Path(home) / "bin" / name).is_file():
                return path
    return next((Path(p) for n in names if (p := shutil.which(n))), None)


def load_scenarios(words):
    """The scenarios whose name contains one of the words, or all of them."""
    found = {}
    for path in sorted(HERE.glob("*.json")):
        name = path.stem.removesuffix("_720p")
        if path.stem not in MANUAL and (not words or any(w in name for w in words)):
            found[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return found


def parse_args():
    dll = {"win32": "marrow.dll", "darwin": "libmarrow.dylib"}.get(sys.platform, "libmarrow.so")
    home = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local/share")) / "marrow"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="parts of scenario names, such as 08 or rings; all when left out")
    parser.add_argument("--jobs", type=int, default=MAX_GAMES, choices=range(1, MAX_GAMES + 1), help="games at once")
    parser.add_argument("--fast-rate", type=int, default=FAST_RATE, help="server ticks per second in long waits; 20 is normal speed")
    parser.add_argument("--repeat", type=int, default=1, help="run every scenario this many times")
    parser.add_argument("--clot", type=Path, help="test this build instead of compiling")
    parser.add_argument("--mod", type=Path, action="append", default=[], help="build of another mod, such as mekanism.clot, for the scenarios that need it")
    parser.add_argument("--out", type=Path, default=ROOT / "dist" / "e2e", help="folder for screenshots and logs")
    parser.add_argument("--java", type=Path, default=find_java(), help="java program of a JDK 25")
    parser.add_argument("--marrow-home", type=Path, default=home, help="folder of the installed Marrow")
    parser.add_argument("--timeout", type=int, default=240, help="seconds before one game counts as stuck")
    parser.add_argument("--failed", action="store_true", help="run only what failed last time")
    parser.add_argument("--list", action="store_true", help="print the scenario names and stop")
    args = parser.parse_args()
    args.dll = dll
    args.out = args.out.resolve()
    if args.clot:
        args.clot = args.clot.resolve()
    for path in args.mod:
        if not path.is_file():
            parser.error(f"no build at {path}")
    args.mod = {path.stem: path.resolve() for path in args.mod}
    return args


def main():
    args = parse_args()
    scenarios = load_scenarios(args.names)
    failed_path = args.out / "failed.json"
    old_failed = set(json.loads(failed_path.read_text(encoding="utf-8"))) if failed_path.is_file() else set()
    if args.failed:
        scenarios = {name: s for name, s in scenarios.items() if name in old_failed}
        if not scenarios:
            say("nothing failed last time")
            return 0
    for name in list(scenarios):
        if missing := [mod for mod in other_mods(scenarios[name]) if mod not in args.mod]:
            del scenarios[name]
            say(f"skipped {name}: needs --mod {' '.join(mod + '.clot' for mod in missing)}")
    if args.list:
        print("\n".join(scenarios))
        return 0
    if not scenarios:
        sys.exit("no scenario has that name")
    if not args.java:
        sys.exit("no Java found: set JAVA_HOME to a JDK 25 or pass --java")
    if args.clot is None:
        args.clot = args.out / "projecte-blood.clot"
        build(args)
    elif not args.clot.is_file():
        sys.exit(f"no build at {args.clot}")

    # The longest first, so no long one is left to run alone at the end.
    times_path = args.out / "times.json"
    try:
        times = json.loads(times_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        times = {}
    queue = sorted(scenarios, key=lambda n: times.get(n, guess_seconds(scenarios[n])), reverse=True)
    queue = [(name, turn) for turn in range(args.repeat) for name in queue]
    total, results, covered, failed_names = len(queue), [], set(), set()
    stop, queue_lock, gate = threading.Event(), threading.Lock(), MemoryGate()

    def worker():
        while not stop.is_set():
            with game_slot(stop) as free:
                if not free or not queue:
                    return
                token = gate.enter(stop)
                with queue_lock:
                    if token is None or not queue:
                        gate.leave(token)
                        return
                    name, turn = queue.pop(0)
                folder = name if args.repeat == 1 else f"{name}.{turn + 1}"
                try:
                    scenario = json.loads(json.dumps(scenarios[name]))
                    passed, seconds, detail = run_game(folder, name, scenario, args, stop)
                except Exception as error:  # Report it as a failure instead of losing the scenario.
                    passed, seconds, detail = False, 0.0, f"runner error: {error!r}"
                finally:
                    gate.leave(token)
                with queue_lock:
                    results.append((folder, passed, seconds, detail))
                    covered.add(name)
                    if not passed:
                        failed_names.add(name)
                    if passed:
                        times[name] = round(seconds, 1)
                    count = len(results)
                say(f"[{count}/{total}] {'pass' if passed else 'FAIL'} {folder} {seconds:.0f} s" + ("" if passed else f"\n    {detail}"))

    start = time.monotonic()
    workers = [threading.Thread(target=worker) for _ in range(min(args.jobs, total))]
    for thread in workers:
        thread.start()
    try:
        while any(thread.is_alive() for thread in workers):
            time.sleep(0.2)
    except KeyboardInterrupt:
        stop.set()
        say("stopping the games")
    for thread in workers:
        thread.join()
    times_path.write_text(json.dumps(times, indent=1, sort_keys=True), encoding="utf-8")
    # A scenario that this run did not reach keeps its old state.
    failed_path.write_text(json.dumps(sorted((old_failed - covered) | failed_names)), encoding="utf-8")
    failed = sorted(r[0] for r in results if not r[1])
    game_time = sum(r[2] for r in results)
    say(f"{len(results) - len(failed)} of {total} passed in {time.monotonic() - start:.0f} s ({game_time:.0f} s of game time)")
    if failed:
        say("failed: " + ", ".join(failed) + f"\nlogs and screenshots: {args.out}")
    return 0 if len(results) == total and not failed else 1


if __name__ == "__main__":
    sys.exit(main())
