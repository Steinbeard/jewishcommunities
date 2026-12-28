**Status:** BUILT 2026-12-06 (section 10); REDESIGN AGREED, NOT BUILT (section 11), Daniel's request to "finish building a really excellent pass of
everything"; xTiger clean against baseline; 50-year soak PASS ([soak report](../testing/2026-12-06-exilarchate-soak.md)). After the soak the
succession was rebuilt on the engine's own election (section 10, "The House of David"), at Daniel's request to use
the base game's succession systems. The open choices of section 9 took the defaults
named there (section 10 lists them). Supersedes the mechanism of
[community claims and Exilarch recognition](2026-11-16-community-claims-and-exilarch-recognition.md) (Press the
Exilarch Claim) and of [the Nagid spec](2026-10-30-the-nagid.md) section 12. Builds on
[yeshiva academies and reach](2026-12-05-yeshiva-academies-and-reach.md) (Gaonates).

**2026-12-28:** Restore the Exilarchate (sections 6 and 11.6) is replaced by [the Exilarch's return](../implementation/2026-12-28-exilarchs-return.md): no price, a petition that shows its reasons, and more places.

# The Exilarchate and the Geonim

## 1. What Daniel asked for (2026-12-06)

- Press the Exilarch Claim is "not flavorful or dynamic at all". The Exilarch, the Geonim and their titles should be
  one **general system**, tied to **Exilarchal succession and recognition**. A larger build, even a window, is
  acceptable if that is what makes the politics of Bavel work.
- **Connect the Exilarch to the Nagid system**, but **hereditary**: the successor is **elected from the Ben Davids by
  the Geonim and the previous Exilarchal candidates**, and **confirmed by the caliph**.
- The Exilarchate **can fall apart** if the caliph refuses confirmation or there is no eligible Ben David.
- A **Ben David** who leads the community of Baghdad (perhaps others) and is **appointed Head of the Jews** can
  **restore** the Exilarchate when none exists.
- **The Exilarch has special powers above an ordinary Nagid.**
- **Two titles** are fine (the Exilarchate and Baghdad's community), whatever works mechanically.
- **Separate seats** for Sura and Pumbedita are right.
- **General enough** that other regions use the same system; **specific enough** that Bavel feels special at game
  start.

## 2. What exists today, and the contradiction

| Piece | State | Problem |
|---|---|---|
| `d_kehillah_exilarchate` | a landless title, `destroy_on_succession`, held beside a community | v47 (2026-10-19) said "no separate title"; 2026-11-16 built one anyway |
| Press the Exilarch Claim | Ben David + vacant title + host opinion ≥ -25 + 100 gold, 150 prestige, at **his own** seat | a button: no Baghdad, no Geonim, no rivals, the AI never takes it, the title does nothing |
| Nagid spec §12 | the Exilarch as the caliph's Nagid | written, never built |
| The Nagid office | built: a realm office held by the leader of the ruler's capital community, confirmed by the ruler (`kehillah_nagid_*`) | none: it is the base this spec builds on |
| Gaonates | built 2026-12-05/06: geonic mark, Proclaim and Restore | none |
| `d_kehillah_gaonate` | the faith's one `head_of_rite` title, by merit or as the office of an academy | its name collides with "a Gaonate" (an academy); section 7 |

Daniel's 2026-12-06 answer settles the contradiction: **two titles** (the Exilarchate and the seat's community).

## 3. The model in one paragraph

The Exilarchate is **a Nagid office of a caliph** with three differences: its holder must be a **Ben David**, its
holder is **chosen by election** among Ben Davids before the caliph confirms him, and it carries **powers beyond the
realm**. Its seat is a community (Baghdad at every bookmark); the seat community uses a new **Exilarchal election**
as its succession law. On a death the election picks the next leader of the seat; the caliph then confirms him as
Exilarch through the Nagid audience (`kehillah_nagid.0001`), or refuses. With no Ben David elected, or with a
refusal, the office **lapses**: the community goes on, led by whoever the election produced, and the Exilarchate is
empty until restored.

## 4. Succession: the Exilarchal election

*As built, this is `kehillah_exilarch_succession_law` and `kehillah_house_of_david_elective` (section 10). The
first build approximated it with a scripted count feeding the appointment succession; the soak review replaced that
with the engine's election.*

**Mechanism.** A new succession law, `kehillah_exilarchal_succession_law`, with a custom election in
`common/succession_election/`. It follows two precedents in this mod: `kehillah_priestly_elective` (a hereditary
line ranked by kinship, used for the Samaritan high priesthood) and `kehillah_sanhedrin_elective` (members as
electors). The engine requires electors to be **rulers**; candidates need not be.

**Candidates** (the engine's character sets, filtered):
- the holder's close and extended family, his courtiers, and Jewish rulers of his faith (same-faith clergy set);
- limited to **adult, free, Jewish men with `ben_david`** first. Others stay in the pool with a heavy penalty, so the
  election **never finds no candidate** (the vacancy failure seen in live tests on 2026-10-19). A non-Davidic winner
  leads the community but cannot be Exilarch: that is one way the office falls apart.

**Electors** (all rulers):
- the dying Exilarch himself (his preference, as in the priestly law);
- **the Geonim**: leaders whose community holds a Gaonate of his faith (`kehillah_leads_geonic_academy_trigger`);
- **the Davidic princes**: Ben David men who lead a community (the "previous Exilarchal candidates" who are rulers).
  Ben David courtiers are candidates but cannot vote, an engine limit.

**Vote strength:** Geonim 2, the Exilarch 2, Davidic princes 1.

**Each elector's score for a candidate:**
- descent: son of the late Exilarch +100, brother +60, grandson +50, other kin +25;
- `ben_david` +200, none -500;
- the elector's opinion of the candidate (×1);
- learning and diplomacy (×2 each), prestige level (×10);
- a Gaon voting: +50 for a candidate who studied at or once headed his academy (`kehillah_alma_mater`).

The result is hereditary in practice (sons usually win) but the Geonim can tip a close contest, as with David ben
Zakkai and Saadia.

**Player choice.** A player Exilarch can name a preferred heir, as the priestly law does (`holder_candidate`).

## 5. Confirmation by the caliph

**Who is the caliph** (`kehillah_exilarch_host`): the holder of the head-of-faith title of the faith of the ruler
who holds the seat's county, if that holder is landed; otherwise the seat county's top liege. For Baghdad this is the
Abbasid caliph in 867, 1066 (a Seljuk vassal; vanilla gives him `d_sunni`) and 1178. Generality: a Fatimid caliph
can host an Exilarch at Fustat, an Umayyad one at Córdoba (section 6).

**The audience.** The seat's new leader asks the host as the Nagid audience does now (`kehillah_nagid.0001`), with
an Exilarchal variant:
- **Confirmed:** the fee is paid, he becomes the Nagid of the host's realm **and** receives `d_kehillah_exilarchate`.
- **Refused:** the host's Nagid office stands, but the Exilarchate **lapses** for this holder. He can ask again after
  the Nagid's dismissal wait (5 years), or someone may restore it later (section 6).
- **AI host:** the Nagid founding value, plus opinion of the claimant, plus +25 if the Geonim voted for him.

**Falling apart.** The Exilarchate is empty when:
- the elected leader is not a Ben David;
- the host refuses;
- the host's realm no longer allows a Nagid (the Jews are not Tolerated, or the teaching is Exclusion);
- the seat community dies.

The title is destroyed (as now) and a global record keeps the **last seat** and the **year it lapsed**.

## 6. Restoring the Exilarchate

**Restore the Exilarchate** (major decision), shown while no Exilarch exists:
- the leader is a **Ben David**;
- he **is the Nagid (Head of the Jews) of a caliph's realm**: his host holds the head-of-faith title of an Islamic
  faith. This answers Daniel's "or other kehillot": Baghdad under the Abbasids, but also Fustat under the
  Fatimids (David ben Daniel's historical bid, 1082-1094) or Córdoba under the Umayyad caliphate;
- at least **one Gaon of his faith** has opinion of him ≥ 0, if any Gaonate stands (recognition);
- cost: **300 gold, 500 prestige**; the host's opinion of him ≥ 25.

Effect: the Exilarchate is granted; his community becomes the **Exilarchal seat** (its succession law changes to the
election). Restoring at the last seat costs half the prestige. This **replaces** Press the Exilarch Claim; the
recorded community claims of 2026-11-16 (David's claim on Baghdad) stay.

## 7. The Exilarch's powers, above a Nagid

He keeps everything a Nagid has: the modifier, a service at the caliph's court, the court relation and the realm news.
In addition:

1. **The Exile beyond the realm.** Communities of his faith in realms of the caliph's faith that have **no Nagid of
   their own** count him as their Head of the Jews (Nagid spec §12): they get the Nagid's protection modifier, and
   each pays him **dues** (a small share of its income, monthly, through the existing income hooks). This makes the
   office worth fighting for.
2. **He confirms the Geonim.** When a Gaonate's community gets a new leader, the Exilarch is asked to confirm him (an
   event to him; the AI confirms unless it dislikes the new Gaon). An **unconfirmed Gaon** keeps the style but his
   academy gains no renown from ordinations until confirmed. This is the lever of the Saadia affair.
3. **Dayyanim of the Exile.** He may appoint the Dayyan (court position) of any community that counts him as Head of
   the Jews, with the community leader's opinion as the AI's guide. Optional; see section 9.
4. **Rank and prestige.** The existing Exilarch rank (306) outranks Gaon (304); monthly prestige; +10 opinion from
   Jewish rulers of his faith; dynasty prestige for the House of David.

**The Geonim's answer:** a Gaon may **withhold recognition** of the Exilarch (a character interaction). While he
withholds:
- the communities in his academy's reach pay the Exilarch no dues;
- the Exilarch loses prestige monthly;
- at the next Exilarchal election the Gaon's vote goes against the late Exilarch's kin, and the caliph's AI weighs
  the dispute when confirming.

Reconciling is an interaction too, with a cost to whoever asks. This is the smallest version of the political
dynamic; a larger one (backing a rival Exilarch, appealing to the caliph to depose a Gaon) is phase 3 in section 8.

## 8. Bavel at game start, and the build phases

**Starts (specific to Bavel):**
- **867:** an authored Exilarch at Baghdad (a Ben David; the current leader there, the invented Yehuda, becomes or
  yields to one). Sura and Pumbedita are separate Gaonates (already built). The Exilarchate is filled and confirmed by
  al-Mu'tazz.
- **1066:** the Exilarchate **lapsed** (Hezekiah's line broke in 1058). David ben Hezekiah is a Davidic prince in
  exile with a recorded claim on Baghdad. He can restore the Exilarchate if he regains Baghdad and is named Nagid.
- **1178:** the Exilarchate **contested**: no Exilarch, a Ben David prince at Baghdad's court, and Samuel ben Ali
  as Gaon of the revived Baghdad academy (already seeded). The election and confirmation play out in the first years.

**Phases:**
1. **Core:** the election law, confirmation and lapse, Restore the Exilarchate, powers 1 and 4, the three starts,
   and removing Press the Exilarch Claim. No new UI. Decisions, events and the existing Nagid views.
2. **The Geonim:** confirmation of new Geonim (power 2), withholding and reconciling recognition, the senior Gaon as
   head of rite (below).
3. **The Leadership of the Exile window:** the Exilarch and the Geonim with the caliph above them, the recognition
   between them, and the claimants; plus deposition through the caliph and rival Exilarchs. Built only if phases 1
   and 2 play well and still feel hidden.

**The senior Gaon as head of rite (phase 2, for Daniel's decision).** The engine allows one `head_of_rite` title per
faith, heading only its holder's rite. Proposed rule: `d_kehillah_gaonate` goes to the **senior living Gaon** (the
most renowned Gaonate, the longest-serving Gaon on a tie) and heads **his** rite. Sura and Pumbedita are Rabbinism
(the Bavli rite); the Land of Israel's academy is Minhag Yerushalmi. So in 867 the head of rite is a Babylonian Gaon
and the Yerushalmi has no engine head, only its Gaon. If Babylon's academies fall and the Land of Israel's Gaonate
is the senior one, its Gaon heads Minhag Yerushalmi, as the Palestinian Gaonate claimed precedence in the eleventh
century. When no Gaonate stands anywhere, the existing merit rule applies (Rabbenu in Ashkenaz). This would replace
Establish the Office of the Gaon. The title should be renamed in localization (for example "the Headship of the
Geonim") so that "a Gaonate" means only an academy.

## 9. Open choices for Daniel

1. **Electors.** "The Geonim and the previous Exilarchal candidates": is the reading in section 4 right (Geonim and
   Ben David community leaders vote; Ben David courtiers can only stand)? The engine will not let courtiers vote.
2. **Which caliphs.** Section 6 lets any Islamic head of faith host an Exilarch (Abbasid, Fatimid, Umayyad). Or only
   the holder of the faith of the Abbasids?
3. **Dues.** A share of income from communities that count him as Head of the Jews: how large? Proposed 5%.
4. **Dayyanim of the Exile (power 3):** in or out?
5. **867 Exilarch:** author a historical Ben David (the line of Natronai and Hisdai), or a representative one?

## 10. As built (2026-12-06)

Daniel asked for the whole pass, then a 50-year soak. The section 9 choices took these defaults: electors as in
section 4; **any caliph** (a landed Muslim ruler who heads his faith) can confirm; dues a **twentieth** of a
community's yearly income; **no Dayyanim** power; a **representative Davidic Exilarch for 867**.

**Files.** `common/scripted_triggers/kehillah_exilarch_triggers.txt` (data model in its header),
`common/script_values/kehillah_exilarch_values.txt`, `common/scripted_effects/kehillah_exilarch_effects.txt`,
`common/modifiers/kehillah_exilarch_modifiers.txt`, `common/decisions/kehillah_exilarch_decisions.txt`,
`common/character_interactions/kehillah_exilarch_interactions.txt`, `common/on_action/kehillah_exilarch_on_actions.txt`,
`events/kehillah_exilarch_events.txt`, `localization/english/kehillah_exilarch_l_english.yml`. Press the Exilarch Claim
(its decision, `kehillah_grant_exilarchate_effect` and its loc) is removed.

**The office.** `d_kehillah_exilarchate` is held beside the seat community (`global_var:kehillah_exilarch_seat`). The
Exilarch carries `kehillah_exilarch_modifier` (2 Prestige and 1 Influence a month, +2 Diplomacy, +5 general and +10
dynasty opinion: above a Nagid's 1 and 0.5). Installing him where the host is an independent ruler and the seat is
its realm seat also makes him its Nagid.

**The House of David** (rebuilt after the soak, 2026-12-06). The Exilarchal seat carries its own title law,
`kehillah_exilarch_succession_law` (`common/laws/kehillah_exilarch_succession_laws.txt`), on the pattern of the Holy
Roman Empire's `princely_elective_succession_law` and the Sanhedrin's law. The install effect adds it; a lapse removes
it, and the seat goes back to the communal appointment. Its election, `kehillah_house_of_david_elective`
(`common/succession_election/`), is the engine's: electors, candidates and each vote show in the seat's Succession
view, a player elector votes there, and the AI votes by the scores below.
- **Electors** (the engine requires rulers): the Exilarch (`holder`, 2 votes); the Geonim (`same_faith_clergy`
  filtered by `kehillah_is_gaon_trigger`, 2 votes each; rabbis are clergy in this mod); princes of David who lead a
  community (`holder_dynasty`, 1 vote).
- **Candidates:** princes of David (`kehillah_davidic_prince_trigger`) of the Exilarch's dynasty and family.
- **AI scores:** himself +40; the Exilarch's son +100, brother or grandson +50, other kin +25 (a Gaon who withholds
  recognition instead scores the Exilarch's kin -75); the Exilarch's own choice +30; learning and diplomacy x2,
  prestige level x10; a Gaon's alumnus +50; opinion tiers +15/+15/-25; a prince the Geonim do not recognize -150; one
  the caliph thinks ill of -60.
- **Not cardinal-style electors:** marking a Gaonate's community a clerical elector title would let vanilla's
  `on_title_gain` (`pam_strip_illegal_cardinalate_effect`) destroy it under a non-theocratic holder.
- **The Gaonate seats keep the communal appointment**: their candidates (the yeshiva's scholars) are courtiers,
  which election sets cannot reach.
- The House of David decision opens `kehillah_exilarch.0010`, which reads the election (`current_heir`, the
  runner-up, the count of electors and of each man's votes) and sends an elector to the Succession view. Removed: the
  scripted count, the stored elect, the +400 appointment score, Back for Exilarch, and the elect news.
  - **2026-12-08: removed (Daniel).** The decision and `kehillah_exilarch.0010` are gone. The event only
    repeated what the seat's own Succession view shows, under Major Decisions, and the vote could not be cast
    in it. A Gaon withholds or restores recognition through the existing character interactions
    (`kehillah_exilarch_interactions.txt`). Also removed: `kehillah_exilarch_is_elector_now_trigger`,
    `kehillah_exilarch_is_candidate_now_trigger`, `kehillah_hod_electors_value` and
    `kehillah_hod_backers_value`, which only the event used.

**Succession.** The title dies with the Exilarch. A day after the seat changes hands (`kehillah_exilarch.0100`), a
Davidic successor asks the host for confirmation three days later (`kehillah_exilarch.0001`: confirm with the gift, 1.5 x medium
gold; a player may waive it; or refuse); anyone else, and the office lapses (`no_heir`). Refusal lapses it
(`refused`) and the prince may not petition again for five years. Yearly catch-ups: a stale pending successor, a
lost seat (`seat_lost`), an unfit Exilarch (`deposed`), and a missed check.

**Restore the Exilarchate** (decision): a Davidic man leading a community, under a caliph or as Nagid; the host
thinks well of him (opinion 0, outlook not hostile) or he is Nagid; at least one Gaon thinks well of him, or no
Gaonate stands; Greatness Healthy; 300 gold and 500 prestige (250 at the last seat). An AI host answers at once; a
player host holds an audience (`kehillah_exilarch.0002`) and refunds the gold if he refuses.

**Powers.** Yearly, communities of his faith in realms of the host's own faith (a Sunni caliph's Exilarch has no writ
in Fatimid Egypt) with no Nagid of their own come under
his seal (`kehillah_exilarch_reshut_modifier`, +3 Stability) and pay him a twentieth of a year's income. New Geonim
(on taking a Gaonate's seat, or proclaiming or restoring one) await his confirmation (`kehillah_exilarch.0020`:
confirm, make him wait, refuse); an unconfirmed Gaonate loses 1 renown a quarter. Interactions: Withhold
Recognition, Recognize the Exilarch, Ask for Recognition, Confirm as Gaon, Petition for Confirmation. A Gaon
who withholds costs the Exilarch 1 Prestige a month (`kehillah_exilarch_disputed_modifier`). AI Geonim withhold at
opinion -40 or below and reconcile at 20 or above, by chance; an AI Exilarch relents toward a Gaon he kept waiting.

**The senior Gaon** (`kehillah_senior_gaon_yearly_effect`). The head-of-rite title, now named *The Headship of the
Sages*, goes to the most renowned Gaon who heads his own Gaonate, and passes to another Gaon whose academy outshines
his by 40 renown. A merit holder who is not a Gaon (Rabbenu) keeps it for life. Merit letters go out only when no
Gaon can hold it. Establish the Office of the Gaon is retired.

**Bookmarks.** 867: Yehuda of Baghdad is a representative Davidic Exilarch, installed on day three, with his sons
Zakkai (ambitious, diplomat) and Natronai (a learned rabbi) at court as the House's candidates; Zakkai is David ben
Zakkai's father. 1066: Baghdad is the seat, lapsed since Hezekiah (1058, `line_broken`); David ben Hezekiah is the
landless claimant. 1178: lapsed since 1175 (`disputed`) under Shmuel ben Eli Gaon; Zakkai the Nasi of Mosul is a
Davidic prince.

**Debug.** `kehillah_exilarch_debug.3` installs, `.4` runs the yearly pulse, `.5` reports the office, seat, the
election's leader, electors and candidates, `.6` kills the Exilarch.

## 11. Redesign: the Exilarch as the Nagid above the Nagids (Daniel, 2026-12-06; built, see 11.8)

### 11.1 What Daniel decided

- **There is only one Exilarch in the world.**
- **The Exilarchate stays a special title.** It passes to an heir, by the House of David's election and by descent. It ties into the Nagid mechanic for confirmation: the Exilarch is a Nagid who holds the Exilarchate.
- **The Nagid stays an office, not a title.** Its confirmation is improved for every Nagid, and the Exilarch uses the same confirmation.
- **Ben David is the only test** for the Exilarch.
- **Electors are the Exilarch and the two leading rabbis nearby.** That means the rabbi leaders of the two greatest yeshivot within medium distance of the seat, not every Gaonate in the world. In 867 these are Sura and Pumbedita. A later Exilarch, say in Byzantium, gets the two greatest yeshivot near his seat.
- **A move of the realm's capital does not end the office.** Confirmation may instead require travel to the ruler.
- **A Christian host can be acceptable as alternate history,** but it should be an empire, so that the office feels settled and universal.

### 11.2 The title

- **It is not destroyed on succession.** `d_kehillah_exilarchate` loses `destroy_on_succession`.
- **It passes at death, before the engine passes on titles.** In `on_death`, the title goes straight to the seat's elected heir (`current_heir`) if he is Ben David. Any other heir means the office lapses, and an outsider never holds it, even for a day. Underage princes may stand, with a penalty so an adult wins when there is one, and a minor heir rules under a regent. The day-after check (`kehillah_exilarch.0100`) corrects any stray result.
- **The House's election stays on the seat community.** The law there is built and tested. The Exilarchate passes with the seat.
- **The office has three states:**
  - **Confirmed:** the Exilarch has all his powers.
  - **Awaiting confirmation:** he holds the title and the style, but his powers sleep. If the host refuses, the title is destroyed and the office lapses. Whether waiting has a time limit is open (11.7).
  - **Lapsed:** there is no title, and a global record keeps the last seat and the year.

### 11.3 The host

- **The host is a caliph above the seat, if there is one.** That means a landed Muslim head of faith over the seat's county, at any tier. The Abbasid caliph of 1066, a Seljuk vassal, still qualifies.
- **Otherwise the host is the seat's top liege, if he is of empire tier.** Under any lesser host the Exilarch cannot be confirmed. He keeps the title, awaiting confirmation, until his community comes under a fit host.
- **In the host's realm, the Exilarch is the Nagid.** He takes the realm's Nagid office in place of the leader of the capital's community. Other realms keep their own Nagids.
- **The office follows the title, not the capital.** A move of the host's capital does not touch it. A new host, from a new ruler or from the seat changing realms, calls for confirmation again (11.4).

### 11.4 Confirmation, for every Nagid

One audience serves an ordinary Nagid and the Exilarch alike. The Exilarch's version adds the Geonim's stance and the House's vote.

- **When:**
  - a new holder takes office;
  - a new ruler succeeds;
  - the seat passes into another realm;
  - a Restore is attempted.
- **Travel.** The holder travels to the ruler's court with a travel plan (`start_travel_plan`, as vanilla's petition to a head of faith does). The audience fires on arrival. No journey is needed if his community lies in the ruler's capital.
- **The gift:** none, customary or lavish.
- **The ruler's answer:** confirm, defer ("come back next year"), or refuse.
- **The AI ruler weighs:**
  - his opinion of the holder;
  - his outlook toward the Jews;
  - the gift;
  - for an Exilarch, whether the Geonim stand behind him.

### 11.5 Electors of the House of David

- **The Exilarch:** 2 votes.
- **The two Geonim of the Exile:** 2 votes each.
  - **Who:** the rabbi leaders of the two most renowned yeshivot of his faith within `squared_distance_medium` of the seat. Each must head his own yeshiva, and Gaonates rank first.
  - **Kept as a list:** a global list (`kehillah_exilarch_geonim`), recomputed yearly and whenever a yeshiva or leader changes. The election's elector filter checks the list.
  - **Fallback:** if fewer than two qualify, the search widens to `squared_distance_large`, then to the whole faith.
- **Princes of David who lead a community:** 1 vote each, if kept (11.7).
- **If no yeshiva qualifies anywhere,** the House is the Exilarch alone, with any princes who vote. He is always an elector, so the election still produces an heir.

### 11.6 Restoring the office

- **Who:** a Ben David who leads a community, while there is no Exilarch.
- **Where:** a community under a caliph, or a community that is the Nagid seat of an empire. That covers Baghdad, Fustat under the Fatimids, and Constantinople under the Byzantines.
- **How:** he travels for the audience (11.4). The caliph is the proper host, so restoring under one costs less.
- **The seat** becomes his community.

### 11.7 Open questions

1. Should princes of David who lead a community still vote, or should the House be only the Exilarch and the two Geonim?
2. Should the Gaon style go to the two House electors, replacing the geonic mark? Or should the mark still decide the style and an academy's reach, with "elector" a separate status?
3. Should an Exilarch awaiting confirmation lapse after some years (say 3), or wait without limit?
4. Which new powers should the Exilarch get, to make him distinct from a Gaon? The Gaon is learning: teaching, rulings, students. The Exilarch is politics: courts, money, dealing with rulers. The candidates:
   1. **Dayyanim of the Exile:** he appoints the judges of the communities under his writ.
   2. **Intercession with foreign rulers:** he pleads for a community in crisis with its own ruler.
   3. **Redeeming captives:** he ransoms Jewish captives anywhere.
   4. **The host's decree:** a privilege for every community under his writ.
   5. **Acknowledging Nagids:** a new Nagid of his faith seeks his acknowledgment.

### 11.8 As built (2026-12-06)

**Defaults taken for the open questions (11.7):**

1. Princes of David who lead a community still vote (1 vote each).
2. "Gaon of the Exile" (an elector) is a separate status. The geonic mark still decides the Gaon style and an academy's reach.
3. An Exilarch awaiting confirmation lapses after **3 years** (`kehillah_exilarch_await_years`).
4. New powers are deferred. The Exilarch keeps the powers of section 10, plus the Nagid office of his host's realm wherever his community lies in it.

**The title.**

- `d_kehillah_exilarchate` no longer has `destroy_on_succession`.
- The House of David's law stands on both the seat and the Exilarchate (`kehillah_exilarch_law_title_trigger`), so the engine passes the two together to the House's choice. This replaces the planned hand-over inside `on_death`. Handing a landless title to a courtier mid-death risks the Kehillah government's Game Over.
- `on_death` (`kehillah_exilarch_on_death_effect`): if the primary heir is not a son of David, the office lapses at once, so no outsider ever holds it.
- `kehillah_exilarch.0100` (three days after the seat changes hands) reconciles any stray result and begins the new Exilarch's wait.
- Candidates: `kehillah_davidic_heir_trigger` (Ben David, male, Rabbanite, free; a boy may stand). A minor gets `kehillah_hod_minor_penalty` (-80) on every vote.

**The states.**

- **Confirmed:** has the title and `kehillah_exilarch_modifier`.
- **Awaiting:** has the title without the modifier. `var:kehillah_exilarch_awaiting` holds the year the wait began, and `var:kehillah_exilarch_seek_mode` holds succession, new_host or restored.
- **Lapsed:** as section 10.

**The host** (`kehillah_exilarch_find_host_effect`):

- a caliph over the seat's county, at any tier;
- otherwise the county's top liege, if he holds an empire;
- otherwise no host. The Exilarch waits, and a player gets a message.

**The journey and the audience.**

- `kehillah_exilarch_seek_confirmation_effect` sets `global_var:kehillah_exilarchate_pending`.
- **A player prince** gets `kehillah_exilarch.0040`. He chooses:
  - in person with the customary gift;
  - in person with a lavish gift (twice the customary; needs the gold);
  - a letter.
  
  A restorer has paid already, so he gets no gift choice. In person starts a travel plan to the host's capital, and the audience opens on arrival (`.0041`). If he is already there, it opens in 3 days. A cancelled trip becomes a letter (`kehillah_exilarch_journey_cancelled`). `.0042` is a safety net after 240 days.
- A letter takes 45 days.
- **An AI prince's journey is abstracted:** 30 days, customary gift.
- **The audience:** `.0001` for an Exilarch and `.0002` for a restorer. The host may:
  - confirm, and take the gift;
  - confirm and waive the gift (player hosts only);
  - defer for a year (`.0001` only);
  - refuse. The office lapses, and a restorer is refunded.
- **The AI host weighs:**
  - opinion;
  - outlook;
  - the gift: lavish +25, a letter or no gift -15;
  - the Geonim: +10 if they accept him, -30 (and more likely to defer) if not.

**Re-confirmation** (`kehillah_exilarch_yearly_effect`):

- A confirmed Exilarch whose host has changed, to another character and another realm, begins awaiting again (new_host) and seeks the new host.
- A new ruler of the same realm continues silently. The realm's Nagid audience handles the new ruler.
- An awaiting Exilarch with no audience pending, who has not been deferred, seeks again every year. After 3 years the office lapses (unconfirmed).

**The Nagid link.** `kehillah_nagid_can_hold_trigger` also accepts `kehillah_exilarch_nagid_trigger`: a confirmed adult Exilarch whose community lies anywhere in his host's realm. A move of the capital no longer unseats him.

**Electors** (`kehillah_exilarch_geonim_refresh_effect`, yearly and on a new leader):

- the two best-ranked yeshivot within `kehillah_yeshiva_reach_respected_sq` of the seat, ranked by fame +1000 if geonic;
- widened to `_renowned_sq`, then to any distance, while fewer than two are found.

Each must have a living adult Rabbanite rabbi leader with a yeshiva, not the seat. They are kept in `global_list kehillah_exilarch_geonim`.

**Restore** (`kehillah_restore_exilarchate_decision`):

- **Who:** a son of David under a caliph, or the Nagid of an empire.
- **Cost:** `kehillah_exilarch_restore_gold_value` (300, x1.5 without a caliph), paid up front and kept in `var:kehillah_exilarch_restore_paid`. It goes to the host if he confirms, and back to the prince if he refuses or no host is found.

**Not built.** The improved confirmation (gift, defer, journey) is for the Exilarch only. An ordinary Nagid keeps the existing audience (`kehillah_nagid.0001`). He is by definition the leader of the capital's community, so he needs no journey.


## 12. Grant a Reshut (2026-12-06)

Daniel approved the hook proposal, then found the first draft ("the Writ of the Exile", a generic favor hook, also usable on Davidic princes) too invented. He chose this historical framing instead. Under the Geonim, the Exilarch licensed the judges and heads of the communities in his districts: his *reshut*, "authority". The mod already calls the communities under his seal his reshut (`kehillah_exilarch_reshut_modifier`).

- **Interaction:** `kehillah_exilarch_grant_reshut_interaction` (`common/character_interactions/kehillah_exilarch_reshut_grant_interactions.txt`), in the Religion category. Player Exilarchs only; the AI does not use it yet.
- **Who:** the Exilarch, once the caliph has confirmed him. An Exilarch still awaiting confirmation sees it greyed out.
- **On whom:** the leader of a community of his faith that is under his seal this year (`kehillah_exilarch_reshut_modifier`; communities with their own Nagid are outside it, as for the dues). The leader must be adult and free, not already hooked by him, and must not lead an academy that withholds recognition.
- **Hook:** vanilla's `granted_clerical_title_hook`, "Debt of Investiture": the weak hook a Head of Faith holds over a cleric he invested. It never expires, so a leader can be licensed only once while the hook stands.
- **Cost:** 150 prestige (`kehillah_exilarch_reshut_grant_prestige_cost`). The proposal said influence, but the Kehillah government has none (`government_has_influence` was removed on 2026-09-07). Cooldown: 1 year.
- **Acceptance:** base +10, plus opinion. -25 if the recipient is a Gaon (an academy head takes no license from the Exilarch). -30 if his own academy (alma mater) withholds recognition. -15 if any Gaon disputes the office. +10 if the Exilarch is Ben David. +10 just.
- **On accept:** the hook; the community gains +5 Stability; the leader +10 opinion of the Exilarch (grateful).
- **On refusal:** a news message for the Exilarch.

## 13. Dues fix (2026-12-06)

Live test: 14 communities under the seal paid 0 gold in all. A landless community earns about half a gold a month, so a twentieth of a year's income rounds to 0. `kehillah_exilarch_dues_value` now adds a fixed sum by the community's Greatness band (`kehillah_dom_tier_greatness_value`): Crisis 1, Strained 2, Healthy 4, Flourishing 6, Legendary 8. It is still capped at what the community holds.

Also fixed: the realm view's Head of the Jews line said "Exilarch Yehuda, his Physician" under the local lord's portrait, but "his" meant the top liege. It now reads "Physician to Caliph al-Mu'tazz" (`kehillah_rv_nagid_line_service`).
