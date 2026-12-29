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
