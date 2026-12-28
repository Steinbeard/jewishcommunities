# Jewish Communities

**[Player wiki](https://steinbeard.github.io/jewishcommunities/)**: the current player's guide, rewritten 2026-12-25: getting started, a page for each system, what's new since 0.2.0, questions and answers, and generated book and building references ([source and build instructions](docs/wiki/README.md)). Where this README and the wiki disagree, the wiki is newer.

A Crusader Kings III mod about the Jewish communities of medieval Europe and the Near East. You
play as the leader of a **Kehillah**, a self-governing Jewish community living inside a Christian
or Muslim host realm. You hold no land. You build up the community's Jewish Quarter, seat its
council and its rabbinic court, train and ordain rabbis, and keep the community alive through its
host's favour and through changes of leadership.

![The Jewish Quarter of Troyes, with its Beit Midrash, Synagogue and community library](docs/images/jewish-quarter.jpg)

## Screenshots

Captured in a 20-year playthrough of the Worms 1066 start (see the [soak report](docs/testing/2026-10-16-20-year-soak-report.md)).

<p align="center">
  <img src="docs/images/realm-pillars.jpg" alt="The Kehillah of Worms: its Jewish Quarter, host charter and the Prosperity, Stability and Greatness pillars" width="360">
  <img src="docs/images/decisions.jpg" alt="Community decisions: Write a Sefer, Send Out Settlers, Learn Torah, Distribute Tzedakah, Convene the Bet Din" width="360">
</p>
<p align="center">
  <img src="docs/images/quarter-map.jpg" alt="The Jewish Quarter of Worms, with its Yeshiva, Great House of the Community, Countinghouse, Hekdesh and workshops" width="740">
</p>
<p align="center">
  <img src="docs/images/library.jpg" alt="The community library, with works sorted by genre" width="740">
</p>
<p align="center">
  <img src="docs/images/event-accusation.jpg" alt="An Accusation: a blood libel at the gates of the quarter" width="360">
  <img src="docs/images/holiday-rosh-hashanah.jpg" alt="An Omen in the Honey, a Rosh Hashanah event" width="360">
</p>
<p align="center">
  <img src="docs/images/bet-din-sitting.jpg" alt="A sitting of the Bet Din, with the host and two guest judges" width="360">
  <img src="docs/images/charter-renewed.jpg" alt="The Charter Renewed, after a change of leader" width="360">
</p>
<p align="center">
  <img src="docs/images/succession.jpg" alt="The leader has died; the player continues as the community's chosen successor" width="360">
</p>

## Current Version

- Mod version: `0.1`
- CK3 version: `1.21` (`Florin`)
- Start dates: 867, 1066 and 1178, with historical communities from England to Kaifeng (the [wiki](https://steinbeard.github.io/jewishcommunities/bookmarks.html) lists the featured characters)

## Playable characters

The 1066 bookmark offers three ways to play:

- **Yitzhak ben Eliezer ha-Levi, Rav of Worms**: leads a well-established Rhineland community with
  its own yeshiva.
- **Shlomo Yitzhaki (Rashi), the Scholar of Troyes**: young, learned, and rabbi of a small, poor
  community in Champagne.
- **Yosef ben Menachem, the Financier of Rouen**: a landless trader with no community of his own.
  After the Norman Conquest he can found a community in England and lend money to the new king.

## Features

### The Kehillah government

- A **landless government** for Jewish communities. The community is a title with no land, and
  its seat is a **Jewish Quarter** in the host's city.
- Leaders are styled **Parnas**, or **Rav** if they are an ordained rabbi. A rabbi earns the title
  **Rabbenu** at high piety.
- **Leadership passes by appointment, not inheritance.** Candidates are scored on merit and on
  their family's standing, and a leader can endorse a successor. When the player's leader dies,
  the game offers "Continue as" the new leader.
- A leader can **step down and take to the road** as a landless adventurer. A landless Jewish
  adventurer can **found a new community** where they stand.

### Prosperity, Stability and Greatness

- Three pillars measure the community's health: **Prosperity** (economy, buildings, income),
  **Stability** (cohesion, justice, protection) and **Greatness** (learning, piety, renown).
- Each pillar sits in one of five bands, from **Crisis** to **Legendary**. Each band gives its own
  modifier, and tooltips break each pillar down by source.
- If Stability falls too low, the community is warned. If it stays that low for a year, the
  community collapses.

### The Jewish Quarter

Nine building lines, 25 tiers in all. Higher tiers need the community's pillars to reach higher
bands.

- **Synagogue**, from a single room up to the Great House of the Community
- **Beit Midrash**, which becomes the House of Debate and then a Yeshiva
- **Countinghouse**, **Market Stalls** and **Workshops**, for income
- **Mikvah**, **Hekdesh** (the communal hospice), **Sofer's Workshop** and **Slaughterhouse**

### Council, officers and householders

<p align="center">
  <img src="docs/images/council.jpg" alt="The Kehillah council, with its Dayyan, Shtadlan, Gabbai, Rosh ha-Shmirah and Ne'emanah" width="360">
</p>

- A **communal council** with five seats: Shtadlan (the community's advocate), Gabbai (treasurer),
  Rosh ha-Shmirah (head of the watch), Ne'eman (trustee) and Dayyan (judge, who must be a rabbi).
  The seats have their own tasks: Raise Communal Revenue, Oversee Construction, Petition the
  Host, Keep the Night Watch, Prepare the Bet Din, and others.
- **Court positions:** Rosh Yeshiva, Sofer, Shochet, Gabbai Tzedakah and Mikvah Attendant.
- **Householder families (ba'alei batim).** Every Jewish family settled at the leader's court
  counts. The head of each family is marked **Ba'al Bayit** and earns a modest income. Each
  family's trade adds to a pillar: merchants to Prosperity, scholars to Greatness, and advocates
  to Stability. When the community has room, it grows from within first: a councillor, or an
  established, capable or wealthy courtier, sets up a household of his own. After that, families
  come from other communities. Families leave when Stability falls or the host turns hostile.
  All of this happens in the background, with a notification when a family comes or goes.

### Rabbis, study and the yeshiva

- A **Rabbi** trait, separate from vanilla's learning traits, with study tracks in Talmud,
  Torah commentary and Jewish thought. The rabbinic faith organization is the **Hakhamim**.
- A **community library**. Commission copies of real works for the Beit Midrash, study them
  with **Learn Torah** or the **Study Torah** scheme, donate them, or **write a sefer** of your
  own.
- **Ordination** comes mainly through a yeshiva (below). A child raised as a rabbi's ward can earn
  his endorsement for yeshiva study, and a Bet Din can invite a scholar to be ordained.
- **Yeshivot.** A rare decision founds a yeshiva, which appears as a building on the map and is
  led by a Rosh Yeshiva. Young scholars enrol and travel there over time. They study under a
  rebbe and with a study partner (chavruta), and are ordained after two years. A yeshiva's
  renown adds to its community's Greatness. Worms, Narbonne and Baghdad start with one.
- **Seek a Rabbi** to fill an empty Dayyan seat.

### The Bet Din and responsa

<p align="center">
  <img src="docs/images/bet-din.jpg" alt="Planning a Bet Din" width="360">
</p>

- **Convene a Bet Din**, an activity where three judges hear a docket of cases: a captive's
  ransom, a silversmith's dispute, a contested dowry, and more. Judges who have mastered the
  relevant texts can make better arguments.
- When none of the judges knows the source, they can **write to a rabbi in another community**
  and wait for his responsum.
- **Gather the Responsa**: collect a rabbi's rulings into a single volume.

### The host realm

- Each community holds a **charter** from its host, with different terms under Christian and
  Muslim rulers: the right to build, security, jurisdiction, market access, the right to lend
  at interest, a walled quarter, and the freedom to study the Talmud.
- Every realm has a **Jewish Settlement Policy** (Banned, Discouraged, Allowed or Encouraged). It
  decides whether new communities may be founded there and what charter terms they get.
  Non-Jewish rulers can raise or lower it by decision. AI rulers review it now and then. They
  weigh their zeal, their debts to Jewish lenders and their grievances against their sense of
  justice, their patrons and the community's value. The notice gives the reason for any change.
- **Expulsion.** When a realm bans Jewish settlement, every community in it is given a year to
  leave. A community can plead through its Shtadlan, offer a ransom, leave in good order, or
  wait. When the year is up it must go, or live in hiding until it is driven out. The crown
  seizes much of its wealth and voids its debts. The community ends and its leader takes to
  the road, free to found a new community elsewhere.
- **Contracts:** lend to a neighbouring ruler, commission a translation, or tutor a noble in
  Hebrew. Each is a chain of challenges that can succeed or fail.
- **The Norman Conquest** brings an invitation to settle in England, followed by royal loans to
  the new king.

### Danger: the crisis as a race

*New in development, November 2026; not yet live-tested.* When a community is threatened, a
**crisis situation** opens on the map and in the Situations list.

- **Agitation is a race** between two bars: the **Armed host** and **Spared**. Whichever fills
  first decides the warning. There is no hidden roll and no countdown; the window shows each
  month's pressure and every named source of points.
- **What drives the Armed host:**
  - the agitator's sermons, which grow with his following as named men join him;
  - a cold sovereign, a holy war, Holy Week;
  - a run of warning events: a sermon in the market, a missing child, a brawl at the well, a
    convert who speaks against the community, and more.
- **How a community pushes back**, through the crisis window's actions:
  - post a watch, lay in provisions;
  - seek the protection of the lord or the Church;
  - go out to the agitator's camp, or have the Dayyan answer him in public;
  - win over the town council, discredit the agitator;
  - appeal to the emperor or the head of the faith;
  - proclaim a fast.
- **If the host rises, a second race** decides whether the quarter is **held** or **struck**:
  - what was prepared gives the defence a head start;
  - the siege presses harder every few days;
  - silver, the stone houses, barred streets and the lord's soldiers can still turn it.
- **Six openings** give each crisis its own shape: a wandering preacher, an accusation that
  will not die, crusaders on the road, debts after a dear year, Holy Week, and the vizier's
  enemies (Granada, 1066).

### Community life

- **Community decisions:** Distribute Tzedakah and Secure Construction Permission.
- Yearly **family disputes** for the leader to rule on, and **protection events** when the
  community is threatened.
- A **community map view** with a roster of every Kehillah and a breakdown of its pillars.
- **Advice lessons** introduce new Kehillah leaders to the community, and show Jewish adventurers
  how to found one.

### Faith, family and culture

- **Holiday events** for Rosh Hashanah, Pesach, Hanukkah and Purim.
- New **Interfaith Marriage** and **Jewish Descent** doctrines. Jewish faiths start with
  marriage outside Judaism forbidden and matrilineal descent.
- **Patronyms** ("ben" and "bat") for Israelite cultures.
- **Kohen** and **Levite** traits, passed from father to son, each with a small monthly
  prestige bonus.
- An **Apostate** trait for characters who leave Judaism.
- Historical and generated Jewish dynasty names.

## Installation

1. Copy or clone this repository into the CK3 mod directory:

   `Documents/Paradox Interactive/Crusader Kings III/mod/jewishcommunities`

2. Create or enable a launcher entry for the mod using `descriptor.mod`.
3. Enable **Jewish Communities** in the CK3 launcher.
4. Start a game from the **1066 Kehillah** bookmark.

The mod targets CK3 `1.20.0.4`. Other game versions may need script or GUI updates.

## Status

The mod is in active development, and not every system has been playtested to the same depth.
The government, succession, Jewish Quarter, council, Bet Din, ordination and yeshiva systems
have all been tested in the live game. The newest additions are less well covered. They
include the patronyms and priestly lines, parts of the yeshiva's student life, and the
responsa letter exchange. Expulsion, the AI rulers' policy reviews and the reworked
householders have not been tested in the live game yet. [ROADMAP.md](ROADMAP.md) has the detailed state of each feature.

## Design

The design specs are in [docs/spec/](docs/spec/), starting with
[v1-kehillah-community.md](docs/spec/v1-kehillah-community.md). Where the build differs from the
specs, [the implementation notes](docs/implementation/v1-kehillah-implementation.md) explain
why. Live playtest logs are in [docs/testing/](docs/testing/).

## Editing localization

Run `python scripts/kehillah_loc_editor.py` for a searchable, local editor of
English text. It saves changes back to the existing `.yml` files. See
[scripts/README.md](scripts/README.md) for usage and safeguards.

## Repository

[github.com/Steinbeard/jewishcommunities](https://github.com/Steinbeard/jewishcommunities)
