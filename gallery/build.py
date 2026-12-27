"""Make the gallery of battle maps from gallery/maps.yml and the pictures in docs/assets/maps."""

import functools
import io
import itertools
import pathlib

import jinja2
import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File, InclusionLevel
from PIL import Image, ImageOps

HERE = pathlib.Path(__file__).parent
PICTURES = HERE.parent / "docs/assets/maps"
ADD = "https://claude.ai/plugins/id/plugin_01D8Yafyrtrq96c4gSrXHQMQ"
OVERVIEW = "maps/index.md"

SMALL, MIDDLE = (360, 240), (720, 480)  # the cards
LARGE = 800  # the width of a map's own picture on a small screen
SOCIAL = (1200, 630)
SOCIAL_EDGE = "#17100e"

_env = jinja2.Environment(
    loader=jinja2.FileSystemLoader(HERE),
    undefined=jinja2.StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)


def _bytes(image, kind, quality):
    out = io.BytesIO()
    image.save(out, kind, quality=quality)
    return out.getvalue()


@functools.cache
def _made(path, changed):
    """The smaller pictures of a map, by the end of their names, and the size of the whole one."""
    whole = Image.open(path).convert("RGB")
    large = whole.resize((LARGE, round(whole.height * LARGE / whole.width)), Image.Resampling.LANCZOS)
    made = {
        f"-{size[0]}.webp": _bytes(ImageOps.fit(whole, size, Image.Resampling.LANCZOS), "WEBP", 60)
        for size in (SMALL, MIDDLE)
    }
    made[f"-{LARGE}.webp"] = _bytes(large, "WEBP", 78)
    social = ImageOps.pad(whole, SOCIAL, Image.Resampling.LANCZOS, color=SOCIAL_EDGE)
    made["-social.jpg"] = _bytes(social, "JPEG", 82)
    return made, whole.size, large.size


def _read():
    data = yaml.safe_load((HERE / "maps.yml").read_text("utf-8"))
    maps = {entry["name"]: entry for entry in data["maps"]}
    pictures = {path.stem for path in PICTURES.glob("*.webp")}
    if len(maps) != len(data["maps"]) or set(maps) != pictures:
        raise PluginError(f"maps.yml and docs/assets/maps differ: {sorted(set(maps) ^ pictures)}")
    for entry in maps.values():
        path = PICTURES / f"{entry['name']}.webp"
        entry["made"], size, large = _made(path, path.stat().st_mtime_ns)
        entry["columns"], entry["rows"] = columns, rows = entry["squares"]
        if size[0] * rows != size[1] * columns or size[0] % columns:
            raise PluginError(f"{path.name} is {size}, which doesn't fit {columns} by {rows} squares")
        address = f"../../assets/maps/{entry['name']}"
        entry["picture"] = {"url": f"{address}.webp", "width": size[0], "height": size[1]}
        entry["large"] = {"url": f"{address}-{LARGE}.webp", "width": large[0], "height": large[1]}
        entry["description"] = (
            f"Free top-down {entry['title'].lower()} battle map for fifth edition (5e), "
            f"{columns}x{rows} squares. {entry['about']}"
        )
        entry["similar"] = [maps[name] for name in entry["similar"]]
    return data


def _cards(depth):
    """A row of links to maps, for a page this many folders below the overview."""
    up = "../" * depth
    small, middle = (f"-{size[0]}.webp" for size in (SMALL, MIDDLE))

    def cards(maps):
        items = [
            f'<li><a href="{up}{m["name"]}/">'
            f'<img src="{up}../assets/maps/{m["name"]}{small}" '
            f'srcset="{up}../assets/maps/{m["name"]}{small} {SMALL[0]}w, '
            f'{up}../assets/maps/{m["name"]}{middle} {MIDDLE[0]}w" '
            'sizes="(min-width: 60em) 350px, 45vw" '
            f'width="{SMALL[0]}" height="{SMALL[1]}" loading="lazy" alt="">'
            f"<strong>{m['title']}</strong> <span>{m['columns']} by {m['rows']} squares</span></a></li>"
            for m in maps
        ]
        return f'<ul class="map-cards">\n{"\n".join(items)}\n</ul>'

    return cards


def add_files(files, config):
    """Add the overview, a page for each map and the smaller pictures. The maps, by their pages."""
    data = _read()
    shared = {"add": ADD, "use": data["use"], "art": data["art"]}
    groups = [(k, list(g)) for k, g in itertools.groupby(data["maps"], lambda entry: entry["group"])]
    overview = _env.get_template("index.md").render(
        maps=data["maps"], groups=groups, cards=_cards(0), **shared
    )
    files.append(File.generated(config, OVERVIEW, content=overview))
    page = _env.get_template("map.md")
    for entry in data["maps"]:
        files.append(
            File.generated(
                config,
                f"maps/{entry['name']}.md",
                content=page.render(map=entry, cards=_cards(1), **shared),
                inclusion=InclusionLevel.NOT_IN_NAV,
            )
        )
        for end, content in entry["made"].items():
            files.append(File.generated(config, f"assets/maps/{entry['name']}{end}", content=content))
    return {f"maps/{entry['name']}.md": entry for entry in data["maps"]}


def structured_data(entry, page, config):
    """What a search engine should know about a map's picture."""
    address = f"{config.site_url}assets/maps/{entry['name']}"
    return {
        "@context": "https://schema.org",
        "@type": "ImageObject",
        "name": f"{entry['title']} battle map",
        "description": entry["alt"],
        "contentUrl": f"{address}.webp",
        "thumbnailUrl": f"{address}-{MIDDLE[0]}.webp",
        "encodingFormat": "image/webp",
        "width": entry["picture"]["width"],
        "height": entry["picture"]["height"],
        "creditText": "Glitnir",
        "representativeOfPage": True,
        "mainEntityOfPage": page.canonical_url,
    }
