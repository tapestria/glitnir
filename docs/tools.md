---
title: Tools
description: >-
  Every tool in Glitnir 0.11.0: rules and dice, characters, campaigns, items, monsters,
  fights and rulings.
---

# The tools

You don't call these yourself. You say what you want, and Claude picks the tool. This list is for
version 0.11.0.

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
:   Rolls a skill check, ability check or saving throw for your characters or for monsters, against
    a number Claude picks or against another creature, such as sneaking past a guard.

## Characters

Add a character `add_character`
:   Builds a character from species, class, ability scores and choices, and lists what is still to
    choose. It can also replace a character to correct a mistake.

Gain a level `level_up`
:   Raises a character by one level and asks for the choices the level brings.

Damage or heal a character `change_hp`
:   For traps, falls and healing outside a fight.

Cast a spell or use an item `cast_or_use`
:   Outside a fight, takes the spell slot, charge or potion off the sheet and gives Claude the
    rules text to apply.

Take a rest `take_rest`
:   A Short Rest or a Long Rest.

## Campaigns

Start a campaign `start_campaign`
:   Begins a new story and saves it to your account.

List the campaigns `list_campaigns`
:   Shows your campaigns, the last played first.

Show a campaign `get_campaign`
:   Shows the characters and any fight in progress.

Delete a campaign `delete_campaign`
:   Deletes a campaign and its characters for good. Claude has to give its exact name. That can't
    be undone. Items and monsters you made stay on your account.

## Things and money

Change what a character owns `change_inventory`
:   Loot, buying, selling, gifts, gold, armor put on or taken off, and magic items attuned.

Find items `find_items`
:   Looks through the SRD's items and the ones you made, with rarity and price.

Make a new item `create_item`
:   Creates a homebrew weapon, armor, potion, ring or other item that works in checks and fights,
    and keeps it on your account.

Remove a homebrew item `remove_item`
:   Removes an item you made from this campaign and your account. Not while a character has it.
    Another campaign that already uses it keeps it.

## Monsters and fights

Find monsters `find_monsters`
:   Looks through the SRD's monsters and the ones you made, the strongest first.

Make a new monster `create_monster`
:   Makes a homebrew monster by changing an SRD stat block, and keeps it on your account.

Remove a homebrew monster `remove_monster`
:   Removes a monster you made from this campaign and your account. Not while it is in a fight.
    Another campaign that already uses it keeps it.

Start a fight `start_fight`
:   Sets up a fight on one of nine maps and rolls Initiative.

Act in a fight `fight_action`
:   Does one thing for the character whose turn it is, such as attack, cast or move, also to a
    square on the map. Then plays the monsters until a player has to choose again, for example
    whether to cast Shield or Counterspell.

End a fight `end_fight`
:   Closes a fight when the foes flee or give up, or the party escapes.

The maps are an open field, a forest road, a river crossing, a cave, dungeon rooms, a temple hall,
a tavern, a town street and a camp.

## Rulings

Make a ruling `make_ruling`
:   A last resort, for a rule Glitnir doesn't apply or an event no rule covers, such as a falling
    chandelier. In a fight, Claude can deal damage, heal, or start or end a condition. Outside a
    fight, it can only bring back a dead character, with 1 Hit Point. Each ruling is marked as one
    and gives its reason. A fight takes five at most, not counting the ones that end a condition.
