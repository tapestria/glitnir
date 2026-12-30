---
title: Tools
description: >-
  Every tool in Glitnir 0.18.0: rules and dice, characters, NPCs, campaigns, stories, items,
  monsters, fights and rulings.
---

# The tools

You don't call these yourself. You say what you want, and your assistant picks the tool. The list is
the same in every AI app, and it is for version 0.18.0.

**Three tools work without an account:** search the rules, read a rules entry and roll dice. All
the others work on a saved campaign, so they ask you to sign in with a free
[Tapestria](https://tapestria.quest) account.

## Rules and dice

Search the rules `search_srd`
:   Finds spells, monsters, items, conditions, classes, species, backgrounds, feats, features and
    rules such as cover or falling in the SRD 5.2, by name or by what they are. No account needed.

Read a rules entry `get_srd_entry`
:   Shows one entry in full, such as a spell's text, a monster's stat block or a rule. No account
    needed.

Roll dice `roll_dice`
:   Rolls any dice, such as 2d6+3 or four d6 keeping the highest three. No account needed.

Make a check or save `make_check`
:   Rolls a skill check, ability check or saving throw for your characters, NPCs or monsters,
    against a number your assistant picks or against another creature, such as sneaking past a
    guard. A friendly NPC is easier to persuade, and a hostile one harder.

## Characters

Add a character `add_character`
:   Builds a character all at once, or one question at a time: the class, the background, the
    species, the ability scores, then the rest. The character can play as soon as those and a name
    are there. It also corrects one: you say only what changes, and the rest stays, wounds and
    belongings included. And it can put a new hero in another's place, or let an NPC join the party.
    In a ready adventure, the name of one of its four heroes is enough.

Gain a level `level_up`
:   Raises a character by one level and asks for the choices the level brings.

Damage or heal a character `change_hp`
:   For traps, falls and healing outside a fight. Works for NPCs too.

Cast a spell or use an item `cast_or_use`
:   Outside a fight, takes the spell slot, charge or potion off the sheet and gives your
    assistant the rules text to apply. Eight spells of an hour or longer, such as Mage Armor and Aid, stay on and
    count in the next fights. NPCs can cast the spells of their stat block, too.

Take a rest `take_rest`
:   A Short Rest or a Long Rest. NPCs take Long Rests only. A Short Rest takes one hour off the
    spells that last, and a Long Rest ends them.

## NPCs

Save an NPC `save_npc`
:   Keeps somebody you don't play: a guard, a merchant, a companion, a villain. An NPC has a stat
    block from the SRD or your own monsters, an attitude, a description, secrets, wounds, belongings
    and money. A campaign keeps up to 30.

The secrets are for your assistant as the Game Master, and it is told not to read them out. They aren't
locked: whoever opens the tool calls in the chat can read them, so don't peek.

**On either side of a fight.** Glitnir plays NPCs as foes or as allies. Up to six can stand on your
side, heroes and allies together. An ally never aims a harmful spell or breath where it would hit a
hero. The party loses only when nobody on its side stands.

**At 0 Hit Points,** an NPC you saved doesn't die at once, as monsters do. They are unconscious and
make Death Saving Throws, like a hero. Your own attack or spell can still kill one who is a foe, unless
you say that it knocks them out. Allies who can help the dying do that before they attack.

**Joining the party.** `add_character` turns an NPC into a hero that you play, with a class. They keep
their wounds, belongings and money. The Game Master's notes about them are deleted.

## Campaigns

Start a campaign `start_campaign`
:   Begins a new campaign and saves it to your account. With the title of a ready adventure as its
    name, that adventure is in it.

List the campaigns `list_campaigns`
:   Shows your campaigns, the last played first.

Show a campaign `get_campaign`
:   Shows the characters, the NPCs, the spells that last, any fight in progress and the part of the
    story that players may know.

Delete a campaign `delete_campaign`
:   Deletes a campaign and its characters for good. Your assistant has to give its exact name.
    That can't be undone. Items and monsters you made stay on your account.

## The story

Plan the story `plan_story`
:   Keeps what the campaign is about: a premise for the players, the truth behind it, acts and scenes.
    When a scene begins, it gives your assistant the notes for it and the secrets of the people in
    it. When one is over, it keeps what happened. It can also begin one of the three
    [ready adventures](play.md#ready-adventures) in a campaign you have.

Show the story plan `get_story`
:   Shows your assistant the whole plan, to go on with it in another chat or before changing it.

Your assistant writes the plan, and Glitnir keeps it. As with NPCs, the secrets are for the Game Master and
aren't locked.

## Things and money

Change what a character owns `change_inventory`
:   Loot, buying, selling, gifts, gold, armor put on or taken off, and magic items attuned.
    NPCs can carry things and money too.

Find items `find_items`
:   Looks through the SRD's items and the ones you made, with rarity and price.

Make a new item `create_item`
:   Creates a homebrew weapon, armor, potion, ring or other item that works in checks and fights,
    and keeps it on your account.

## Monsters and fights

Find monsters `find_monsters`
:   Looks through the SRD's monsters and the ones you made, the strongest first.

Make a new monster `create_monster`
:   Makes a homebrew monster by changing an SRD stat block, and keeps it on your account.

Remove homebrew or an NPC `remove_creation`
:   Removes an NPC from the campaign, or an item or monster you made from this campaign and your
    account. Not while it is in use: an item that somebody has, a monster whose stat block an NPC
    uses, or a monster or NPC in a fight. Another campaign that already uses your item or monster
    keeps it.

Start a fight `start_fight`
:   Sets up a fight on one of 34 maps, with allies at your side if you have any, and rolls
    Initiative.

Act in a fight `fight_action`
:   Does one thing for the character whose turn it is, such as attack, cast or move, also to a
    square on the map. Then plays the monsters and allies until a player has to choose again, for
    example whether to cast Shield or Counterspell. [Six Reactions](play.md#reactions) stop the
    fight like this.

End a fight `end_fight`
:   Closes a fight when the foes flee or give up, or the party escapes.

The [battle maps](maps/index.md) have a page each, with a picture and what matters in a fight there.

### How fights play

- **Monsters fight whoever they can reach**, the weakest first. A hero who holds the only door or a
  corridor takes the blows of all who come through it. Foes who throw or shoot can still aim past
  them.
- **The action comes last.** Casting a spell with the action ends the turn, and so do a Dodge, a Help
  and a character's only attack. Move and use the Bonus Action first. The turn
  goes on after several attacks, and after a hit that a smite can follow.
- **One spell slot a turn,** as the rules say. A cantrip can still follow.
- **Smites need a hit.** Divine Smite, Searing Smite, Shining Smite and Ensnaring Strike are cast
  right after the hit they go with.
- **Grapple and Shove** take one attack of the Attack action, not the whole of it.
- **Shooting next to a foe** has Disadvantage, with a ranged spell attack too.
- **Webs, spikes and other areas stay** on the map while the spell lasts: Web, Entangle, Grease, Spike
  Growth, Moonbeam and others. Spirit Guardians moves with its caster.
- **Many class features are part of a fight,** such as Rage, Reckless Attack, Turn Undead, Stunning
  Strike and Quickened Spell. Ask your assistant how to use one.
- **Resistance holds** against magic weapons and spells.
- **The dying can be stabilized** with Spare the Dying, a Healer's Kit or a Medicine check.
- **The reply says why**, such as "misses (Disadvantage: Dodge)".

## Rulings

Make a ruling `make_ruling`
:   A last resort, for a rule Glitnir doesn't apply or an event no rule covers, such as a falling
    chandelier. In a fight, your assistant can deal damage, heal, or start or end a condition. Outside a
    fight, it can only bring back a dead character or NPC, with 1 Hit Point. Each ruling is marked
    as one and gives its reason. A fight takes five at most, not counting the ones that end a
    condition or apply the text of something in the fight, such as a spell.
