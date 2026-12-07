**Status:** asked for by Daniel on 2026-12-06 ("add kallahs as a special activity for Gaonim that brings in a ton of guests, as an extension of the yeshiva system"). Built 2026-12-06; see section 9.

# The Kallah

## 1. What it was

The *kallah* months, Adar and Elul, were when the Babylonian academies of Sura and Pumbedita filled:

- **Who came:** students and scholars from across the Diaspora, many of them men who worked the rest of the year and studied at home.
- **The tractate:** the Gaon announced it in advance. Through the month he and the heads of the rows expounded it.
- **The seating:** the assembly sat in fixed rows, with the most senior scholars (*allufim*) in front.
- **The questions:** in the Adar kallah the questions sent by distant communities were read aloud and answered. The answers went home as *teshuvot* (responsa), and the communities' gifts came with the questions.

The kallah was the moment when an academy's reach became visible: the Exile came to the Gaon.

## 2. The activity

`activity_kehillah_kallah`, "Kallah of the Academy":

- **Host:** a Gaon, meaning the Rabbanite leader of a community whose yeshiva bears the geonic mark (`kehillah_leads_geonic_academy_trigger`). He must be adult, free, not hosting during a crisis, and have no Kallah within a year.
- **Cost:** gold to feed and house the rows (`kehillah_kallah_gold_cost_value`). The donations usually repay it.
- **Venue:** the host's own quarter (the Bet Din's landless pattern: `province_filter = domicile_domain`).
- **Guests:** many.
  - `max_guests = 100` (vanilla's ecumenical council has the same).
  - `open_invite = yes`, so any qualified Jew of the host's faith may ask to come.
  - Guests get two months to arrive.

### Invitation rules (all on by default)

| Rule | Who |
|---|---|
| The academy's disciples | Its enrolled students and its alumni (`kehillah_alma_mater`), wherever they live |
| Sages of the Exile | Rabbis of the host's faith: leaders and courtiers of communities in the academy's reach, best Learning first, up to 30 |
| Leaders in the academy's reach | Kehillah leaders of the faith whose community lies in its reach |
| The great of the Exile | The Exilarch, the Geonim of the Exile and every other Gaon |
| Your own scholars | The host's adult Jewish courtiers |

### Phases

1. **The Rows Are Seated** (7 days). The Gaon decides who sits in the first row (`.0001`):
   - the most learned: renown;
   - the most generous: gold;
   - the princes and leaders: prestige, and their opinion.
2. **The Tractate** (30 days, the month itself). Halfway through, the examination (`.0010`):
   - **Examine strictly:** renown and piety, but every guest gains a little stress.
   - **Teach gently:** the guests' opinion of the host.
   - **Let the rows dispute:** more Learning for every guest.
3. **The Questions of the Exile** (10 days). The letters of the communities in reach are read (`.0020`). The host answers:
   - **every question:** renown, and the asking leaders' opinion;
   - **with a request for support:** gold for each asking community;
   - **only the greatest communities:** prestige.

### At the close

**The host** (`.0099`, a summary event):

- **Renown:** +5, plus 1 per four guests, up to 25 in all.
- **Greatness:** a deed of 10, plus 1 per three guests, up to 40 in all.
- **Prestige.**
- The year is recorded on the community title.

**Every guest:**

- **Rabbi XP** in the academy's focus. An enrolled student also gains mastery toward semicha.
- **Opinion of the host.**
- A Kehillah leader's community gains a small Greatness deed: "our sages sat in the rows."

### Intents

**Host:**

- **Expound the Tractate:** extra renown.
- **Welcome the Gifts of the Exile:** extra donations.
- **Raise Disciples:**
  - up to three enrollable courtiers who attended enrol (the most learned first);
  - alumni who attended think better of him (+15).
  - (Dropped when built: "the academy draws students more readily for a year".)

**Guest:**

- **Sit in the Rows** (the default): extra study.
- **Bring Our Question** (Kehillah leaders only): Stability for the asker's own community.
- **Seek the First Row:** prestige, and a chance to be named *Alluf*, a five-year prestige modifier.
- **Make Friends:** a chance of a new friend among the guests.

### Pulse actions, while a phase is active

- **A dispute in the rows:** two guests argue a point. One gains prestige, and they think less of each other.
- **A brilliant student:** a guest's answer silences the hall. He gains Learning XP and the host's regard.

## 3. AI Gaonim hold Kallot

CK3 never plans an activity for a landless host. The Kallah uses the Bet Din's landed stand-in (docs/spec/2026-11-15-ai-hosted-sittings-via-stand-in.md), with its own variables:

1. **The yearly pulse:**
   - **Who:** an AI Gaon at home, able to host, not hosted in the last year.
   - **Chance:** 35% a year (`kehillah_kallah_ai_yearly_chance`).
   - **How:**
     - a landed Gaon plans it himself;
     - otherwise a landed stand-in plans it, chosen in the Bet Din's order: the quarter's count, then his liege, then the top liege.
2. **The handoff** (`on_start`): the activity passes to the Gaon (`set_activity_host`), and he pays the cost.
3. **Gathering** (`.0100`):
   - The Gaon takes a random host intent.
   - Up to `kehillah_kallah_ai_forced_guests` (20) AI guests are added outright: disciples first, then sages and leaders in reach.
   - Every qualifying player is invited.
4. **Waiting:** phase 1 waits for the guests (`.0101` after 60 days), as a stand-in Sitting does.

A player is therefore invited to the Kallot of AI Gaonim (Sura and Pumbedita in 867) if he is their alumnus, a rabbi or leader in their reach, or the Exilarch.

## 4. Not built

- **The two kallah months.** CK3 has no Hebrew calendar, so a Kallah can be held in any month, once a year.
- **The announced tractate.** The academy's existing focus stands in for it.
- **The Questions phase stays separate from the she'elah system.** Answering does not create she'elah records.

## 5. As built and live-tested (2026-12-06)

**Live test (867 bookmark, playing Amram Gaon of Sura via the console `play` command):**
- Planned from the Activities list. The only valid location is the Gaon's own quarter (Kufa). 44 invitations went out.
- 20 came (19 guests and the host). The rows were seated on 26 April, the examination came on 19 May, the Questions of the Exile on 6 June, and the close on 14 June.
- Pulse actions fired (7 activity-log entries).
- The close gave academy fame +15, a moderate Greatness bonus and 110 prestige.

**Fixed during the test:**
- `reserved_guest_slots` and `max_guests` need literal numbers. A script value there is a parse error.
- The activity's name is now "Kallah". The UI builds "Host a [name]" and "Plan [name]", so "Convene a Kallah" read badly.
- Academy-fame changes are variables and never showed in tooltips. The options now show "Your academy's fame: +N".
- The Greatness deed at the close read the attendance variable in the title's scope (`kehillah_change_pillar_effect` evaluates AMOUNT there). It now saves the number first.
- Gold was too rich: the support option paid 100 gold for a 40-gold Kallah. The communities now send `kehillah_kallah_gift_per_community` (4) each, half again with Receive the Gifts. The generous seating pays 1 gold per guest (it was 2).

**Not working: AI-hosted Kallot.** The landed stand-in (here the Caliph, for Pumbedita's Gaon) never plans the activity. In five months no handoff happened, and the Bet Din's AI Sittings, which use the same pattern, also made three attempts and no handoff in the same game. Player-hosted Kallot work; AI Gaonim do not host yet.
