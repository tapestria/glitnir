---
title: Play with Claude
description: >-
  How to connect Glitnir to Claude, start a 5e campaign, make a character, go on in another chat
  and delete a campaign.
---

# Play with Claude

Glitnir is a free rules referee for fifth edition adventures. Claude tells the story and plays
the people in it. Glitnir rolls the dice, does the arithmetic, runs the fights and remembers your
characters. It is built on [Doomring](https://doomring.tapestria.quest/), the 5e rules engine for
Python. You sign in with a free [Tapestria](https://tapestria.quest) account, so that your
campaigns are there in every chat. Rules questions and dice work without one.

## Connect

A connector gives Claude extra tools. There is nothing to install.

[Add to Claude](https://claude.ai/plugins/id/plugin_01D8Yafyrtrq96c4gSrXHQMQ){ .button .primary }

1. Open Glitnir's page in Claude with the button, and add it.
2. In a new chat, press **+**, choose **Connectors** or **Plugins**, and turn Glitnir on. Then ask
   for a game. Claude asks you to sign in when the first campaign begins.

On a Team or Enterprise plan, an owner of the organization has to add it first.

For now, only Claude's own apps can sign in to Glitnir. Support for other apps is planned.

### Add it by hand

If the page doesn't open:

1. Open Claude's [Connectors page](https://claude.ai/customize/connectors). In the app, choose
   **Plugins** in the sidebar, or **Customize** and then **Connectors**.
2. Choose **Add**, then **Add custom connector**, and paste this address:

    ``` { .text .address }
    https://mcp.tapestria.quest/mcp
    ```

3. Under **Sign-in method**, choose **OAuth**, with **Claude's OAuth client (CIMD)**.
4. Under **Other options**, open the menu with the three dots and turn on **Sign in when needed**.
   Then choose **Add**, and turn Glitnir on in a new chat as above.

A free Claude account can have one connector added by hand.

## Start a game

Copy one of these into a new chat:

``` { .text .prompt }
Start a solo fifth edition adventure for me. I'm a level 1 dwarf cleric, and you pick the rest. Open in a tavern where something is about to go wrong.
```

``` { .text .prompt }
Add a level 5 elf wizard who knows Fireball to my campaign. Then three wolves charge the party across an open field, from 60 feet away. The wizard answers with Fireball.
```

``` { .text .prompt }
What does Fireball do in the fifth edition rules if I cast it with a level 5 slot? Roll its damage.
```

## The story

Claude tells the story, and Glitnir keeps its plan. So a later chat goes on with the same people, the
same secrets and the same trouble. The plan has three parts:

- **The premise** is what you may know: the place, the trouble, the mood and what should stay out.
- **The acts** are the large questions of the story. Each one has a way to end.
- **The scenes** are planned a few at a time. When one begins, Claude gets its notes and the secrets
  of the people in it. When it is over, Claude can note what came of it.

Say what you like, and let Claude write the rest:

``` { .text .prompt }
Plan a story for my campaign: a quiet harbor town, a missing lighthouse keeper, nothing too dark. Don't tell me the secrets.
```

The secrets aren't locked. Whoever opens the tool calls in the chat can read them, so don't peek.

### Ready adventures

Three adventures are ready to play, each for one evening. They come with their scenes, people with
secrets, fights that fit the size of your party, and four finished heroes to choose from. Every scene
can be won by talking, by a trick or by a fight.

- **No Rings at Pennyford** (level 1, light): on the day of a wedding the rings are gone, and two
  families are rolling up their sleeves.
- **The Quiet Guests of Eelwick** (level 2, eerie): in a village of eel fishers the drowned walk home
  at dusk, sit down at their old tables and say nothing.
- **No Light on Tarrow Pass** (level 3, bold): two hundred travellers are on a mountain pass in a
  snowy night, and the fire that guides them is out.

``` { .text .prompt }
Start the ready adventure "No Rings at Pennyford" for me, and show me its ready heroes.
```

## Make a character

Tell Claude who you want to play, and let it pick the rest. Or decide everything yourself:

``` { .text .prompt }
Help me make a new character for my campaign. Ask me one question at a time.
```

Glitnir gives Claude the next question and its options: the class, the background, the species, the
ability scores, and then equipment, skills and spells. As soon as the basics and a name are there,
the character is saved and can play. The other questions can wait.

Something is wrong, or you changed your mind? Say only what should change:

``` { .text .prompt }
Brom should be a human, not a dwarf. Keep everything else.
```

Belongings, money and wounds stay. A choice that no longer fits is taken off, and the reply names
it. To gain a level, just say so.

## Watch the fight on a map

When a fight starts, Claude has a link to a page that shows it: the map in color, who stands where,
and how everyone is doing. It follows the fight by itself, on a phone too. A foe that no hero can
see isn't on it. Ask for the link at any time:

``` { .text .prompt }
Give me the link to the map of this fight.
```

The page is private. Sign in there with the account that you chose when you connected Glitnir. To let your friends watch on
their own phones, press **Let anyone with the link watch** on the page and send them the link. They
need no account and can't change anything. You can make it private again at any time. One link serves
all fights of a campaign, and it ends when you delete the campaign.

## Bring in an NPC

Claude can save the people you meet, and Glitnir remembers them. In a fight, Glitnir plays them on
either side:

``` { .text .prompt }
Vero the gate guard likes us. Save her as an NPC. Then two goblins attack, and she fights at our side.
```

When an NPC should travel with you as a hero that you play, ask Claude to let them join the party.
They get a class, and keep their wounds, belongings and money.

## Reactions

When a hero could use one of these Reactions, the fight stops and asks you:

- **Shield** and **Counterspell**, for whoever can cast them.
- **Deflect Attacks**, for a Monk.
- **Uncanny Dodge**, for a Rogue of level 5 or higher.
- **Superior Hunter's Defense**, for a Ranger who is a Hunter of level 15 or higher.
- **Stone's Endurance**, for a Goliath.

Opportunity Attacks happen by themselves, and they use up the Reaction. A hero can hold them back to
keep it for one of the others:

``` { .text .prompt }
Mira makes no Opportunity Attacks for now. She keeps her Reaction for Shield.
```

Readied actions and most other Reactions, such as Feather Fall, aren't played. Hellish Rebuke is cast
on the caster's next turn.

## Continue in another chat

Say "Continue my campaign". Claude finds it on your account, even in the middle of a fight. Only
your account can open it.

## Delete a campaign

To delete a campaign, ask Claude to delete it by its name. That can't be undone. Items and monsters
you made stay on your account.

## What Glitnir keeps track of

- **The story:** its premise, acts and scenes, and what came of them.
- **Characters** from level 1 to 20: Hit Points, Armor Class, skills, spells, spell slots and
  features.
- **Spells that last:** eight spells of an hour or longer, such as Mage Armor, Aid and Death Ward,
  count from one fight to the next. A Short Rest takes one hour off them, and a Long Rest ends them.
- **NPCs:** a stat block, an attitude, a description, secrets, wounds, belongings and money.
- **Belongings:** gold, equipment and magic items, including new ones that Claude invents.
- **Fights** against more than 300 monsters, on [28 maps](maps/index.md), from an open field or a
  tavern to a ship's deck, a desert oasis or the rooftops of a town. On twelve of them the ground has
  different heights. Glitnir plays the monsters and your allies. You choose what your heroes do.
  Monsters go for whoever they can reach, so a hero who holds a door takes the blows.
- **Your own items and monsters:** they stay on your account, so every campaign of yours can use
  them.
- **Rulings:** when the rules can't decide something, Claude can, and the reply says so.

It covers the rules in the System Reference Document 5.2, which follows the 2024 rules, and not
other published books.

In a fight, the action comes last: casting a spell with it ends the turn, and so does a character's
only attack. Move and use your Bonus Action first.

Some spells, items and class features aren't automated yet. For most of the spells and items, Glitnir
gives Claude the rules text to apply. What it can't run at all is refused, nothing is spent, and
Claude can look up the text. See
[What isn't covered](https://github.com/tapestria/doomring/blob/main/packages/glitnir-mcp/README.md#what-isnt-covered).

## If something goes wrong

**"Needs you to sign in", but no sign-in page opens.**
:   The connector was added without sign-in, and Claude can't change that afterwards. Remove it,
    then add it again with steps 2 to 4 above.

**My campaign isn't there.**
:   You may be signed in with another account. Disconnect Glitnir in Claude's settings, connect it
    again and sign in with the other one.

**Claude rolls dice or decides hits by itself.**
:   Say "Use Glitnir for that roll."

**"Too many calls for this account."**
:   Wait a minute and go on.

**A fight closed by itself.**
:   The reply says why. Usually Glitnir was updated in the middle of it, or neither side could finish
    the fight. The characters keep what they had after their last action.

**A rule looks wrong.**
:   Write to [support@tapestria.quest](mailto:support@tapestria.quest) with the rule and what
    happened, or [open an issue](https://github.com/tapestria/glitnir/issues).

For what we store and how to have it deleted, see the [privacy policy](privacy.md).
