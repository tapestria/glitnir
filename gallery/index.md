---
title: Free battle maps for 5e
description: >-
  {{ maps|length }} free top-down battle maps for fifth edition (5e): tavern, forest road, cave, ship,
  castle, crypt, desert and more. Save them, or fight on them in your AI app.
hide:
  - navigation
  - toc
---

# Free battle maps for 5e

{{ maps|length }} places to fight, seen from above. All of them are built into Glitnir, so you can play on
them in your AI app: Glitnir rolls the dice, moves the monsters and knows every wall. Or save
a picture for your own table.
{ .lead }

[Connect your AI app](../play.md#connect){ .button .primary }
[Add to Claude]({{ add }}){ .button }

{% for name, members in groups %}
## {{ name }}

{{ cards(members) }}

{% endfor %}

## How to use them

**In your AI app:** [add Glitnir](../play.md#connect), then ask for a fight on one of the maps. Each
map's page has sentences to copy, one of them for a first game. In a fight, Glitnir gives your
assistant the map as rows of letters and signs, not as a picture. Only the open field has nothing to draw. The picture shows the
same squares, so you can keep it open beside the chat.

**At your own table:** the pictures have no grid and no letters on them. One square is 5 ft, or
64 pixels in the picture. {{ use }}

{{ art }}

## What the words mean

Walls
:   They block the way and the view. So do trees, pillars, tents and other solid things.

Low cover
:   Tables, crates, boulders and broken pillars. They give half cover, and you can cross them.

Slow ground
:   Brush, mud, water, sand, webs and rubble. Every foot through it costs two.

Heights
:   You go up and down by stairs, ladders and ramps only. Height counts as distance.
