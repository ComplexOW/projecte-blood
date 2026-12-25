# ProjectE for Marrow (unofficial)

An unofficial port of [ProjectE](https://github.com/sinkillerj/projecte) (MIT) to [Marrow](https://marrowmc.com), written in Blood, for Minecraft 26.4.1. It is not made or endorsed by the ProjectE authors.

Every item has an EMC value. Put an item in the transmutation table to learn it and turn it into EMC, then spend EMC on any item you know.

[PARITY.md](PARITY.md) lists what matches upstream, what differs and what Marrow cannot do yet.

## Build

Needs Marrow 0.3.8. Built and tested on a source build of Marrow from just before that release.

```sh
marrow check . --blood
marrow test .
marrow fuse --compile . -o dist/projecte-blood.clot
```

In-game checks are described in [tests/e2e](tests/e2e/README.md).

## Commands

Permission level 2 is required.

- `/projecte emc add|remove|set|test <player> <value>` and `/projecte emc get <player>`
- `/projecte knowledge learn|unlearn|test <player> <item>` and `/projecte knowledge clear <player>`
- `/projecte showbag <color> <player>` for online players

## License

MIT. See [LICENSE](LICENSE), [LICENSE-UPSTREAM](LICENSE-UPSTREAM) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
