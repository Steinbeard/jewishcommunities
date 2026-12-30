**2026-12-24 note:** the giving rules changed. The name for giving, shares, letters and reminders are gone; a need is now
an appeal on the map, and families help to pay. Read
[what is built](../implementation/2026-12-24-kehillah-contracts-stage-1b-appeals.md) first.

**2026-11-20 note:** the gold in step 3 now goes through mutual aid. A settled struck or expelled
crisis opens a rebuild or exiles need, and the "Word from…" tzedakah sends a share to it. All of these
gifts count toward the community's name for giving. See
[mutual aid section 9.6](2026-11-20-mutual-aid.md).

**Status:** BUILT 2026-11-12; source/xTiger checked with the prior 16-error baseline unchanged. Live validation is pending. This extends the active Community Crisis and Recovery system; it does not replace the crisis community's own phase actions.

# Neighbouring community crisis aid

A crisis should be an event in a regional Jewish network, not only in the community under attack. The existing settlement-network definition is reused: a neighbouring community is another registered Kehillah within vanilla's `squared_distance_medium` band. This is deliberately geographic rather than based on a shared ruler, so an imperial realm does not turn into one implausibly instant relief network.

## Sequence

1. When a crisis enters Agitation, every eligible neighbouring leader receives *News from [Kehillah]*. They may send tzedakah, proclaim a fast, send their Shtadlan to advocate, or decline. Tzedakah transfers a small amount of gold to the threatened leader, grants the giver piety and Greatness, creates a ten-year grateful-opinion tie, and adds only five points to the threatened community's Spared race. Prayer and advocacy have smaller race effects.
2. Once the host ruler has given the political settlement, those same neighbours receive *Word from [Kehillah]*. The report differentiates an averted threat, a defended quarter, a bought-off host, a struck quarter, and expulsion.
3. A spared/held/bought-off community can receive a confidence-restoring gift or thanksgiving. A struck or expelled community can receive rebuilding funds, an offer of temporary shelter for displaced households, or a public fast. Relief and shelter directly advance the existing Recovery Endure track if it remains open.

The offer of shelter is intentionally represented as temporary refuge and recovery capacity, not as an automatic permanent migration. Population transfer needs a dedicated migration/refugee system before it can safely change community membership, titles, and domiciles.

## No hook for tzedakah

**2026-11-20 amendment (Daniel):** the *patron* of a completed mutual-aid appeal (its largest giver)
now gains a favour hook on the community it helped. Ordinary gifts and shares still give no hook. See
[mutual aid section 10.4](2026-11-20-mutual-aid.md).

Tzedakah creates a durable grateful-opinion modifier (+20, decaying over ten years), while prayer creates a smaller +8 modifier. It does **not** create a weak hook: routine communal charity should create reciprocal trust and memory, not a legally enforceable personal claim. A later covenant, loan, or negotiated resettlement can use hooks where an explicit obligation is part of the fiction.

## 2026-12-29 addendum: the community in danger is told

**Status:** built, xTiger reports nothing on the changed files. **Not played.**

Daniel asked whether the community that receives this help sees anything. It did not: the gold, the points toward Spared and the opinion arrived without a word.

- **One event, a week after the call.** *Our Neighbors Answer* (kehillah_crisis_network.0003) goes to a player whose community sent for help. It names one leader for each kind of help (a favor called in, money, a Shtadlan, a fast), with portraits, and says when others did the same. Its tooltip gives the gold received and the size of the push toward Spared. One event for everybody, because several neighbours can answer on the same day. If nobody helped, there is no event.
- **The answer** is one option, a letter of thanks: each helper's opinion of the leader rises by 5. The size and the option are the agent's choice, not Daniel's.
- **Where it is kept:** the lists kehillah_crisis_helpers_favor, _gave, _spoke and _prayed, and the variables kehillah_crisis_helpers_gold, _points and _lord, on the community's title. They are emptied at the next crisis.
- **Not covered:** help sent after the crisis (*Word from [Kehillah]*). Gifts that go through a mutual-aid appeal already send a message; a direct gift, shelter and a fast still do not. A leader who dies within the week takes the report with him.
- **How to check:** on the player's community, `event kehillah_crisis_debug.1` opens a warning, then `event kehillah_crisis_debug.30` shows the event with invented helpers.

## 2026-12-29, second addendum: one report afterwards, and help that differs before and after

**Status:** built; xTiger reports nothing on the changed files; the open game reloaded every event. **Not played.** Supersedes steps 1 to 3 of the Sequence above, and "Not covered" in the first addendum.

Daniel: "we need to combine the two resolution events for a nearby community ... the options are seemingly the same as at the beginning ... The ways to help should be distinct." They were: money, prayer and a third choice, both times. After an attack a neighbour read *The Kehillah of X Is Attacked* on the seventh day and *Word from X* on the eighth. Both offered money.

| | What a player reads | Ways to help |
|---|---|---|
| **Before** | *News from X* (kehillah_crisis_network.0001) | Money for guards: gold, small push toward Spared. The Shtadlan to their ruler: moderate push if his Diplomacy is medium or better, else small. A lord's favor, where one is owed. A fast: Piety and their thanks only |
| **Broken into** | *The Kehillah of X Is Attacked* (kehillah_grave_news.0001), the only report, on the ninth day | Money to their appeal (straight to them when none is open). A captive's ransom. Those who fled may come and live with us. Or the prayer for the dead |
| **Held, or paid off** | *Word from X* (kehillah_crisis_network.0002) | Money for lost earnings, or for the empty chest. Or thanks |
| **Driven out without an attack** | *Word from X*; the edict's own news passes these players over | Money toward settling elsewhere |
| **The danger passed** | a line in the feed, as before | nobody needs help |

- **A neighbour always gets the report of an attack**, whatever other grave news he had lately, because he was called on for help. The limits for everyone else in range are unchanged.
- **Shelter is real now.** "Open our community to displaced households" moved nobody and cost Stability. The new choice calls in the people who fled the attack (kehillah_pogrom_refugees_effect), whichever community they were making for, on the terms of *Refugees* (kehillah_refugee.0001). It shows only when somebody fled (severity 40 or more).
- **Gone:** the second fast and the opinion for giving thanks. Computer leaders lost the fast and the empty shelter too, so more of them send money or nothing.
- **Messages to a player who was helped:** a gift outside an appeal (kehillah_crisis_gift_came), and his people being taken in elsewhere (kehillah_shelter_given), from either event.
- **Large windows** (big_event_window): both neighbours' reports, and the leader's own *The Danger Passes / The Quarter Holds / The Quarter Is Breached* (kehillah_crisis_chronicle.0001), *A Seal from the Court* (kehillah_crisis.0202), *An Account of What Befell Us* (.0090) and *The Kehillah Is Failing* (kehillah_crisis_recovery.0200). The breach now shows the leader of the host, and the account shows the ruler. Scenes with a small choice stay small.
- **Choices that are the agent's, not Daniel's:** the Shtadlan's push (12 or 6 of 100, was 3), the fast's (0, was 2), and which windows are large.
- **How to check** (test save): `event kehillah_grave_news_debug.0011` (money), `.0017` (people who fled), `event kehillah_crisis_debug.31` (paid off), `.32` (driven out), `.33` (the message for a gift), and `event kehillah_crisis_network.0001` in a real warning nearby.
