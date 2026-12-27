---
title: Free {{ map.title|lower }} battle map for 5e, {{ map.columns }}x{{ map.rows }}
description: >-
  {{ map.description }}
image: assets/maps/{{ map.name }}-social.jpg
image_alt: >-
  {{ map.alt }}
hide:
  - navigation
  - toc
---

[All battle maps](index.md)
{ .map-back }

# {{ map.title }} battle map

{{ map.about }}
{ .lead }

<figure class="map-picture">
<img src="{{ map.large.url }}" srcset="{{ map.large.url }} {{ map.large.width }}w, {{ map.picture.url }} {{ map.picture.width }}w" sizes="(min-width: 72em) 1088px, 95vw" width="{{ map.picture.width }}" height="{{ map.picture.height }}" alt="{{ map.alt|e }}" fetchpriority="high">
</figure>

[Add to Claude]({{ add }}){ .button .primary }
<a class="button" href="{{ map.picture.url }}" download="glitnir-{{ map.name }}.webp">Save the picture</a>

{{ use }}
{{ art }}
{ .map-use }

## The place

{{ map.place }}

<dl class="map-facts">
<dt>Size</dt><dd>{{ map.columns }} by {{ map.rows }} squares, {{ map.columns * 5 }} by {{ map.rows * 5 }} ft</dd>
<dt>Picture</dt><dd>{{ map.picture.width }} by {{ map.picture.height }} pixels, {{ map.picture.width // map.columns }} to a square, no grid</dd>
<dt>Walls</dt><dd>{{ map.walls }}</dd>
<dt>Low cover</dt><dd>{{ map.cover }}</dd>
<dt>Slow ground</dt><dd>{{ map.slow }}</dd>
<dt>Heights</dt><dd>{{ map.heights }}</dd>
</dl>

## What matters in a fight

{% for line in map.fight %}
- {{ line }}
{% endfor %}

## Play it with Claude

[Add Glitnir](../play.md), and paste this into a chat:

``` { .text .prompt }
{{ map.start }}
```

By the numbers of the SRD 5.2, this is a moderate fight for four heroes of level {{ map.level }}. With
fewer heroes, ask for fewer foes. If you have no campaign yet, Claude begins one and makes a hero with
you first.

## Foes that fit

{% for foe in map.foes %}
- **{{ foe.name }}**, challenge {{ foe.cr }}: {{ foe.why }}.
{% endfor %}

They are all from the SRD 5.2, and Glitnir plays them.

## Story hooks

{% for hook in map.hooks %}
- {{ hook }}
{% endfor %}

## Similar maps

{{ cards(map.similar) }}
