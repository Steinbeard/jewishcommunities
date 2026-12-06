**Status:** proposal, 2026-12-06. Not built. Daniel's direction in the conversation of 2026-12-06; the open
choices are in section 9. Supersedes the mechanism of
[community claims and Exilarch recognition](2026-11-16-community-claims-and-exilarch-recognition.md) (Press the
Exilarch Claim) and of [the Nagid spec](2026-10-30-the-nagid.md) section 12. Builds on
[yeshiva academies and reach](2026-12-05-yeshiva-academies-and-reach.md) (Gaonates).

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
