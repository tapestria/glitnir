---
title: "Glitnir: RPG Tools"
description: >-
  Play fifth edition (5e) with your AI assistant as the Game Master. Glitnir rolls the dice,
  runs the fights and remembers your characters. Free for three campaigns with four characters each.
hide:
  - navigation
  - toc
---

<div class="hero" markdown="1">

<span class="brand-logo" aria-hidden="true"></span>

# Glitnir: RPG Tools

Play fifth edition (5e) with your AI assistant as the Game Master. Glitnir rolls the dice, runs the
fights and remembers your characters.
{ .lead }

<!-- stores -->

</div>

## Connect the app you use

Glitnir is an MCP server: a set of tools that you add to your AI app by its address. It isn't tied to
one app, and there is nothing to download, except a small extension for SillyTavern. Choose your app with the buttons above, or read
[all the steps](play.md#connect). An app that we haven't tested can't save campaigns until we let it in.

Then open a new chat, choose Glitnir there and ask for a game. When your first campaign begins, you
sign in with a free [Tapestria](https://tapestria.quest) account. Rules questions and dice need no account. The
[privacy policy](privacy.md) says what is saved.

## Three prompts to copy

Start a solo adventure:

``` { .text .prompt }
Start a solo fifth edition adventure for me. I'm a level 1 dwarf cleric, and you pick the rest. Open in a tavern where something is about to go wrong.
```

Once you have a campaign, try a fight:

``` { .text .prompt }
Add a level 5 elf wizard who knows Fireball to my campaign. Then three wolves charge the party across an open field, from 60 feet away. The wizard answers with Fireball.
```

Ask about a rule:

``` { .text .prompt }
What does Fireball do in the fifth edition rules if I cast it with a level 5 slot? Roll its damage.
```

## A turn in a fight

Brom, a level 1 dwarf cleric, faces two goblins. You say: "I cast Sacred Flame on the first
goblin." Your assistant calls Glitnir, and Glitnir answers like this:

``` { .text .reply }
Brom casts Sacred Flame.
Goblin Minion 1 rolls a dex save: 9 vs DC 13 (Sacred Flame), fails.
Goblin Minion 1 takes 4 radiant damage (now Bloodied).
Goblin Minion 2's turn begins.
Goblin Minion 2 attacks Brom: rolls 16, hits.
Brom takes 4 piercing damage.
Goblin Minion 1's turn begins.
Goblin Minion 1 attacks Brom: rolls 8, misses.
-- Round 2 --
Round 2, Brom's turn: has action, bonus action, 30 ft of movement, reaction left.
On the map (column,row; one cell is 5 ft):
- Brom: 7/11 HP, at 5,7
- Goblin Minion 2: unhurt, at 9,8, 20 ft away
- Goblin Minion 1: Bloodied, at 9,7, 20 ft away
```

The goblins' turns are already played. Your assistant tells what happened as part of the story, and
asks what Brom does next.

[See all the tools](tools.md)

## What it keeps track of

- **The story:** what the campaign is about, its acts and scenes, and what happened so far. Your
  assistant writes it, and Glitnir keeps it for the next chat. Or take one of three
  [ready adventures](play.md#ready-adventures).
- **Characters** from level 1 to 20: Hit Points, Armor Class, skills, spells, spell slots and
  features. Make one all at once or one question at a time, and correct it by saying only what
  changes.
- **NPCs:** the guard, the merchant, the companion and the villain, with their wounds, belongings
  and secrets. They can fight against you or at your side, and even join the party.
- **Belongings:** gold, equipment and magic items, including new ones that your assistant invents.
- **Fights** against more than 300 monsters, on [34 maps](maps/index.md), from an open field to a
  ship's deck, a desert bazaar or a market under the earth. Glitnir plays the monsters, who go for
  whoever they can reach, and your allies. You choose what your heroes do, and the fight stops to ask
  you when a Reaction such as Shield, Counterspell or Uncanny Dodge could help.
- **A live map:** a page that shows who stands where. It is private until you share its link with
  your friends.
- **Your own items and monsters:** what your assistant makes for you stays on your account, ready
  for your next campaign.
- **Campaigns:** say "Continue my campaign" in another chat and go on, even in the middle of a
  fight.
- **Rulings:** when the rules can't decide something, your assistant can, and the reply says so.

## What it doesn't do yet

- It covers the System Reference Document 5.2, which follows the 2024 rules, and not other
  published books.
- Some spells, items and class features aren't automated. For most of the spells and items, your
  assistant gets the rules text to apply.
- In a fight, the action comes last: casting a spell with it ends the turn, and so does a
  character's only attack. Move and use your Bonus Action first.
- Readied actions aren't played, and neither are most Reactions. The
  [Play page](play.md#reactions) names the seven that are.
- You can't add maps of your own. Light and doors that open or close aren't part of the ready ones.
- Experience points, homebrew spells and homebrew classes aren't kept.
- Apps other than Claude, ChatGPT and SillyTavern can't save campaigns.
  [Which apps work](questions.md#which-apps-does-it-work-with)

More tools are planned.

## What it costs { #free-to-use }

Glitnir is free for three campaigns at a time with four living characters each. The Glitnir plan raises that to
50 campaigns with six each, for 3 USD a month plus tax where it applies. [See pricing](https://tapestria.quest/pricing).

Glitnir is made by [Tapestria](https://tapestria.quest), a persistent AI RPG by a solo developer. It is
built on [Doomring](https://doomring.tapestria.quest/), the 5e rules engine for Python, which is open
source.

The name comes from Norse myth: Glitnir is the hall of Forseti, where disputes are settled.
