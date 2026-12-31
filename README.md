# Jewish Communities

A Crusader Kings III mod in which you lead a **Kehillah**: a Jewish community with its own council,
court, library and money, inside a city that belongs to someone else.

- **[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3841299043)**: subscribe and play
- **[Player's wiki](https://steinbeard.github.io/jewishcommunities/)**: how each system works, and whole campaigns told in pictures
- **[Getting started](https://steinbeard.github.io/jewishcommunities/getting-started.html)**: installing, and your first year step by step
- **[What's new](https://steinbeard.github.io/jewishcommunities/whats-new.html)** since version 0.2.0
- **[Report a bug](https://github.com/Steinbeard/jewishcommunities/issues)**

![The Jewish Quarter of Worms in 1066: a large synagogue, a study hall and a full market](docs/images/start-worms-quarter.jpg)

**Version 0.9.0, a Beta, for Crusader Kings III 1.21 "Florin".** No DLC is needed.

## What you do

- **Judge.** Three judges, three cases a year, forty cases in all. Answer from a book you have
  studied, meet your colleagues' objections, and count the votes. The people you ruled on go on
  living in your community.
- **Study and write.** 119 historical works and six ways of reading them. Your own books are
  bought, copied, praised and sometimes banned.
- **Build the Jewish Quarter** and find the people to work in it.
- **Deal with your host.** A charter says what you may build, what you pay and how far you are
  protected. It can be improved, and it can be lost.
- **Work for lords:** loans, translations, taxes, news, a physician. Each job is a pin on the map.
- **See danger coming,** and have weeks to act before it arrives.
- **Hand over.** The community appoints its next leader. You can prepare someone, but you cannot
  simply leave the seat to your child.
- **Or play the ruler,** and decide the status of the Jews in your realm.

<p align="center">
  <img src="docs/images/start-fustat-year-in-bed.jpg" alt="The Rambam with his sister-in-law Rivka and her daughter Miriam, after his brother's death at sea" width="410">
  <img src="docs/images/start-granada-poem.jpg" alt="Granada, October 1066: a poem against the vizier is recited in the square" width="410">
</p>

## Where to begin

Three start dates, 867, 1066 and 1178, with
[nineteen featured characters](https://steinbeard.github.io/jewishcommunities/bookmarks.html).
For a first game, take **Yitzhak ben Eliezer ha-Levi, Rav of Worms, in 1066**. A short lesson
opens by itself. Dozens of other communities can be picked from the map.

## Install

Subscribe on the **[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3841299043)**, then make a playset with Jewish
Communities and nothing else.

Or from the repository, for the newest build:

1. Clone or download this repository into
   `Documents/Paradox Interactive/Crusader Kings III/mod/jewishcommunities`.
2. Copy `descriptor.mod` up into the `mod` folder, rename the copy `jewishcommunities.mod`, and add
   the line `path="mod/jewishcommunities"`.
3. In the launcher, make a playset with Jewish Communities and nothing else.
4. Start a new game from one of the mod's three bookmarks.

The mod replaces many windows of the base game and several lifestyle trees. Mods that change the
interface, religion, governments or perks are likely to clash.

## How finished it is

The systems above are all in the game and hold up over long campaigns. Some of what was added in the
last days of December 2026 has been tested only a little. Winning land for a Jewish realm is the least
finished part. Each page of the wiki ends by saying how well its subject has been tested, and
[ROADMAP.md](ROADMAP.md) has the state of every feature.

## For contributors

- [ROADMAP.md](ROADMAP.md): what is built, what is tested, what comes next. Start here.
- [docs/spec/](docs/spec/): the designs. [docs/implementation/](docs/implementation/): what was
  really built, and why it differs.
- [docs/implementation/vanilla-overrides.md](docs/implementation/vanilla-overrides.md): every vanilla
  file and definition the mod replaces, to check after each game update.
- [docs/release/publishing.md](docs/release/publishing.md): how a release is built and uploaded.
- `python scripts/kehillah_loc_editor.py`: a local editor for the English text. See
  [scripts/README.md](scripts/README.md).
