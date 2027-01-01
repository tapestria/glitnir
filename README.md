# Glitnir: RPG Tools

Glitnir is an MCP server for AI chat apps. It gives a fifth edition (5e) Game Master its tools: rules
lookup, dice, characters, campaigns, items, monsters, NPCs and fights. Your AI assistant tells the
story. Glitnir rolls the dice, does the arithmetic, runs the fights and remembers the characters.

It is free for three campaigns with four living characters each, and made by
[Tapestria](https://tapestria.quest), a persistent AI RPG by a solo developer.

## Connect

Glitnir isn't tied to one app. Its address is:

```text
https://mcp.tapestria.quest/mcp
```

The [Play page](https://glitnir.tapestria.quest/play/) has the steps for Claude, ChatGPT and other
apps. Rules questions and dice work without an account. Saved campaigns need a sign-in.

## Links

- [Website](https://glitnir.tapestria.quest/)
- [The battle maps](https://glitnir.tapestria.quest/maps/)
- [The tools](https://glitnir.tapestria.quest/tools/)
- [Privacy policy](https://glitnir.tapestria.quest/privacy/)
- Support: [support@tapestria.quest](mailto:support@tapestria.quest)
- [Doomring](https://github.com/tapestria/doomring), the open source 5e rules engine for Python that
  Glitnir is built on.

## This repository

It holds the website. To build it:

```bash
pip install -r requirements.txt
mkdocs serve
```

The build makes the gallery of battle maps from `gallery/maps.yml`: a page for each map, its card on
the overview, the smaller pictures and the sharing images. To add a map, write an entry there and put
its picture, seen from straight above and without a grid, at `docs/assets/maps/NAME.webp`. The build
stops when one of the two is missing or the picture doesn't fit the squares.

The buttons for each app where Glitnir can be added come from `stores.yml`. A new app is one entry
there, and its steps on the Play page. When an app lists Glitnir in its directory, change the entry's
`link` and `status`, and what the Play and Questions pages say about that app.

All colours, fonts and the logo are set in `docs/assets/brand.css`.
The site's own pages don't use `icon.png` and `icon-512.png` there: they keep the icon's old addresses
working for other sites.

## Licence and attribution

The website's code and text are under the [MIT License](LICENSE). The Glitnir server isn't open
source. The rules engine it is built on, [Doomring](https://github.com/tapestria/doomring), is open
source. The pictures of the battle maps in `docs/assets/maps` aren't under the MIT License:
[their page](https://glitnir.tapestria.quest/maps/) says what you may do with them. The Lora font in
`docs/assets/fonts` is under the [SIL Open Font License](docs/assets/fonts/lora-OFL.txt).

This work includes material from the System Reference Document 5.2 ("SRD 5.2") by Wizards of the
Coast LLC, available at <https://www.dndbeyond.com/srd>. The SRD 5.2 is licensed under the
[Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/legalcode).
Glitnir is not affiliated with or endorsed by Wizards of the Coast.
