---
title: Tools
description: >-
  Every tool in Glitnir 0.10.0: rules and dice, characters, campaigns, items, monsters,
  fights and rulings.
---

# The tools

You don't call these yourself. You say what you want, and Claude picks the tool. This list is for
version 0.10.0.

**Three tools work without an account:** search the rules, read a rules entry and roll dice. All
the others work on a saved campaign, so they ask you to sign in with a free
[Tapestria](https://tapestria.quest) account.

## Rules and dice

Search the rules `search_srd`
:   Finds spells, monsters, items, conditions, classes, species, backgrounds, feats and features
    in the SRD 5.2, by name or by what they are. No account needed.

Read a rules entry `get_srd_entry`
:   Shows one entry in full, such as a spell's text or a monster's stat block. No account needed.

Roll dice `roll_dice`
:   Rolls any dice, such as 2d6+3 or four d6 keeping the highest three. No account needed.

Make a check or save `make_check`
:   Outside a fight, rolls a skill check, ability check or saving throw with the numbers on a
    character's sheet.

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
    be undone.

## Things and money

Change what a character owns `change_inventory`
:   Loot, buying, selling, gifts, gold, armor put on or taken off, and magic items attuned.

Find items `find_items`
:   Looks through the SRD's items and your campaign's own, with rarity and price.

Make a new item `create_item`
:   Creates a homebrew weapon, armor, potion, ring or other item that works in checks and fights.

## Monsters and fights

Find monsters `find_monsters`
:   Looks through the SRD's monsters and your campaign's own, the strongest first.

Make a new monster `create_monster`
:   Makes a homebrew monster by changing an SRD stat block.

Remove a homebrew monster `remove_monster`
:   Takes a homebrew monster out of the campaign.

Start a fight `start_fight`
:   Sets up a fight on one of nine maps and rolls Initiative.

Act in a fight `fight_action`
:   Does one thing for the character whose turn it is, such as attack, cast or move. Then plays
    the monsters until a player has to choose again.

End a fight `end_fight`
:   Closes a fight when the foes flee or give up, or the party escapes.

The maps are an open field, a forest road, a river crossing, a cave, dungeon rooms, a temple hall,
a tavern, a town street and a camp.

## Rulings

Overrule the rules `make_ruling`
:   A last resort, for a rule Glitnir doesn't apply or an event no rule covers, such as a falling
    chandelier. In a fight, Claude can deal damage, heal, or start or end a condition. Outside a
    fight, it can only bring back a dead character, with 1 Hit Point. Each ruling is marked as one
    and gives its reason. A fight takes five at most, not counting the ones that end a condition.
