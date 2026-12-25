# Book merchants: dealers come to the community

**Status: APPROVED 2026-12-07; SLICE 1 BUILT 2026-12-07, xTiger clean, live test UNRUN ([checklist](../testing/2026-12-07-book-merchants-test-checklist.md)); slices 2 and 3 not built.** Requested by Daniel on 2026-12-07: "Can we make it so
you can buy books from merchants to acquire sefarim?" He suggested a dynamic price (how rare the
book is, whether the merchant specializes in books, a Stewardship check against the merchant). He
also wanted events and income for player merchants, and asked whether merchants should come to the
community instead. Agreed direction: **merchants come to the community.** This adds a route to
[V48 acquisition](v48-sefarim-acquisition.md) and does not replace it. It is the first build of
the "discovery through people and events" direction in the
[2026-11-15 discovery addendum](2026-11-15-sefer-discovery.md#addendum--accessible-catalog-now-contextual-discovery-later).
Daniel approved this document and slice 1 on 2026-12-07. ROADMAP stays
authoritative for status.

## 1. Decision

- **Seek a copy (V48) stays exactly as it is.** It is the reliable route: a fixed price, a known
  delay, always available. Missing foundational books lower Greatness, and copies now wear out
  ([lifespans, 2026-12-07](../implementation/2026-11-24-sefer-condition-and-genizah.md)). A
  player must never depend on luck to replace a Bavli tractate.
- **A merchant visit is an opportunity, not a service.** Every few years a dealer arrives with a
  few named books for sale. The player cannot summon a dealer or choose the stock. The price can be
  better or worse than Seek a copy, and the copy arrives at once, without using the community's
  one commission slot.
- The price is built from visible factors. It is shown through vanilla's script-value breakdown
  tooltip, never as numbers in prose (the mod's rule: odds and effects go through vanilla tooltip systems).
- Three slices, each built and live-checked before the next:
  1. **Visiting dealers** for Kehillah players and AI communities (§2–§7).
  2. **Redeeming looted books (pidyon sefarim)** (§8).
  3. **Player merchants** as sellers (§9).

## 2. Who comes

The visitor is a real character, so the player can see who they are and come to know a house.
The visitor is chosen in this order:

1. **A Jewish merchant house:** a `merchant_government` ruler of a Jewish faith, within
   `squared_distance_large` of the community's seat. Invitation letters already search for the
   same set ([invitation letters, slice 1b](2026-11-25-invitation-letters.md)). The house sends
   its ruler or a Jewish courtier as its factor.
2. **A non-Jewish merchant house** in the same range. Christian and Muslim traders did deal in
   Hebrew books, often ones looted in war.
3. **A travelling dealer**, created for the visit when no house is in range (a Jewish courtier
   with some Learning and Stewardship). Before about 900 he is a **Radhanite**, which fits the 867
   start. He stays as a pool character afterwards, so the same dealer can come back.

**Specialists.** A dealer is a book specialist if he holds the character flag
`kehillah_book_dealer`. Travelling dealers always have it. A merchant house's factor gets it once,
by chance, on his first visit (higher if his Learning is high); after that it is permanent, so a
house's reputation stays the same from visit to visit. Specialists bring more stock and better
copies, and charge less.

## 3. When dealers come

There is one yearly roll per community title, in the existing yearly library pass. It needs a
registered library and no visit in the last **2 years**. The chance is a script value that shows
its own breakdown:

| Factor | Chance |
|---|---|
| Base | 10% |
| Countinghouse in the Quarter | +5% |
| Each Prosperity band above Healthy | +5% |
| Seat in a city holding | +5% |
| Yeshiva reach (Respected / Renowned / Illustrious) | +2 / +4 / +6% |
| Known as a book-buyer (§6), each point | +3% |
| Cap | 40% |

AI communities use the same roll and settle it in script, without an event (§7).

## 4. The stock

A dealer brings **2 works, or 3 if a specialist**, drawn from the works that are already in
circulation, that this community does not own, and that it has not banned. Works held by libraries
near the dealer's home are weighted up. Each item is one physical copy with:

- **Condition**, rolled: specialists Sound 70%, Worn 25%, Fragile 5%; other dealers 40/40/20.
  The copy enters the library at that condition, with a life inside the condition's band.
- **Origin**, the minhag region it comes from (the dealer's home region, or a holding library's).

A dealer offers an **Unrecorded** work (§5) only with a small chance, and specialists are much
likelier to offer one. This is the "rare find" moment: the only way besides the distant network to
reach a book no registered library holds.

## 5. Price

The price is gold paid by the leader. **The gold goes to the dealer character**, never into the
air: an AI merchant house gets richer, and so does a player merchant (§9). Price = base × the sum
of the modifiers below. Its floor is `minor_gold_value`. Every factor shows as its own line in the
tooltip.

**Base, by rarity.** Rarity is how many libraries in the `kehillah_libraries` registry hold the
work. A generated per-work count value is needed, in the same generator pattern as the existing
per-work library values.

| Rarity | Libraries holding it | Base |
|---|---|---|
| Common | 6 or more | 0.6 × `major_gold_value` |
| Uncommon | 3–5 | 1.0 × |
| Scarce | 1–2 | 1.5 × |
| Unrecorded | 0 | 2.5 × |

For reference, V48's surplus-manuscript purchase costs 1.0 × `major_gold_value`. So a common book
from a dealer is a bargain, and a scarce one costs more but arrives a month sooner and needs no
known source.

**Modifiers:**

| Factor | Change |
|---|---|
| Demand: Foundational or Essential in our rite | +25% |
| Demand: banned in our rite | not offered (dealers know their market) |
| Dealer: book specialist | −15% |
| Dealer: non-Jewish house | +20% |
| Condition: Worn / Fragile | −25% / −50% |
| Origin: another minhag region | +15% |
| Haggling (§6): good / fair / poor | −20% / 0 / +15% |

Language: a copy carries the work's own language, as every copy does. It does not change the
price; the existing language rules already make a foreign-language book harder to study.

## 6. The event

**"A Dealer in Books"** (event namespace `kehillah_book_merchant`). The dealer's portrait is
shown. Its flavour text names his house and origin, and the stock is listed as one line per book:
title, rarity, condition, and the price as a tooltip value. Options:

- **Buy [work]**, one option per item, shown while affordable. Buying removes the item from the
  stock and reopens the event, so the player can buy more than one.
- **Haggle**, once per visit, before any purchase. A Stewardship `duel` against the dealer, so the
  success chance appears in vanilla's duel tooltip. The result is good, fair or poor, applied to
  all prices of this visit. A poor result is only a worse price; the dealer never walks out, and
  nobody is harmed.
- **Send him on his way.** No cost.

**Being known as a book-buyer.** The community title has a `kehillah_book_buyer_rep` variable,
0–5: +1 for each visit where something was bought, −1 for every 5 years without a purchase. It
raises the visit chance (§3) and, at 3 or more, the chance that a merchant house's factor arrives
as a specialist. Clamp it with both bounds (a min-only clamp sets the variable to 0).

A bought copy goes into `kehillah_library_works` at once. This uses the same add path as V48
completion, with its ownership check, and sets condition and life. It does not touch the
commission slot. The buy also records a small "bought from [dealer]" line for the book card's
Your copy section, if that is cheap to add. Otherwise this is left for later.

## 7. AI communities

The AI uses the same roll. When the AI gets a visit, it buys at most one item: the one it values
most (Foundational in its rite, then rarity), and only if the price is under half its gold. It
never haggles, and it pays the dealer the same way. This keeps books moving between AI libraries
and gives AI merchant houses an income stream, which §9 builds on. No event fires for the AI, and
no news is sent unless the book is Scarce or Unrecorded. In that case it goes to the existing
ledger news.

## 8. Slice 2: Redeeming looted books

Historically, redeeming plundered books, like redeeming captives, was a communal duty. **Trigger:**
when a registered library is lost to sack, expulsion or destruction (the existing loss path; the
exact hook is confirmed at build time), a dealer may carry part of its collection. After 1–3 years
he visits a Jewish community within large distance, preferring the nearest one with a Bet Din or
yeshiva.

- His stock is up to 4 works from the lost library, in Worn or Fragile condition. The dealer is
  usually a non-Jewish house.
- **Redeem them all** costs the sum of the prices less 20%, plus **+medium piety**. Each copy
  keeps its provenance: a `kehillah_prov_<work>` variable pointing to the lost title, shown on the
  card as "from the library of Mainz".
- **Redeem one**: a normal purchase, with +minor piety.
- **Refuse:** the books are lost to the registry. No penalty; the community could not afford it.
- Later, possibly: return a redeemed copy to the community when it is re-founded, for Greatness.
  Not part of slice 2 unless Daniel asks for it.

## 9. Slice 3: Player merchants

**SUPERSEDED 2026-12-07** by [book contracts and the demand for books](2026-12-07-book-contracts-and-demand.md): player merchants and adventurers take contracts posted by communities instead. Kept as design history.

A player who is a `merchant_government` ruler (any faith) gets the dealer's side. Within this slice
it is driven by events only, with no new window:

- **Book chest:** a variable list on the merchant holding up to 3 works, with condition. It is
  filled by a **"Manuscripts for Sale"** event. That event fires now and then when the merchant is
  at or near a *book centre*: a community whose library holds many works or has a Scriptorium.
  He buys stock there at that place's price (a common work costs little where it is common).
- **Selling:** when the merchant is near a Jewish community missing a chest book, that community's
  leader asks for it ("Do you carry the Sifra?"). The price uses §5 from the buyer's side, so a
  book that is common at the centre and scarce here makes real money. Haggling is reversed: the
  player's Stewardship works for them. The AI community pays the player in gold, and the copy goes
  into its library.
- **Looted stock:** a player merchant near a sacked Jewish community may be offered its books
  cheaply (§8 in reverse). He can sell them back to a Jewish community for piety and gold, or sell
  them to anyone for gold only.

**Open for slice 3:** how a 1.21 merchant's position is read in script (domicile, caravan, trade
route). This must be settled against vanilla's merchant script before slice 3 is specified in
detail. Nothing here adds or changes a government.

## 10. Files (slice 1)

- `events/kehillah_book_merchant_events.txt`: the visit event and the AI settle event.
- `common/scripted_effects/kehillah_book_merchant_effects.txt`: choose dealer, build stock, buy,
  haggle and reputation.
- `common/script_values/kehillah_book_merchant_values.txt`: visit chance and price, with their
  breakdowns.
- Generated: per-work rarity counts and stock-item buy effects, from
  `scripts/kehillah_library_catalog.py`'s data. No hand-written per-work blocks.
- `events/kehillah_book_merchant_debug_events.txt`: `kehillah_book_merchant_debug.1` forces a
  visit with a specialist, `.2` with a non-Jewish house, `.3` logs the price breakdown of every
  stock item via `debug_log`, `.4` sets the book-buyer reputation.
- Loc in `localization/english/kehillah_book_merchant_l_english.yml`.

No government, succession-law or title-history changes.

## 11. Verification (slice 1)

1. xTiger: nothing new on the touched files.
2. Debug `.1` in Worms 1066: the event shows the dealer, 3 items, each price's tooltip lists its
   factors, and the haggle duel shows a chance.
3. Buy one item: it appears in the Beit Midrash at the rolled condition, gold moves from the leader
   to the dealer, the event reopens with the rest, and the commission slot is unaffected.
4. Haggle good and poor (rerun with the leader's Stewardship set high or low): prices move as
   expected.
5. Ten-year AI run: some AI libraries grow through purchases, no error.log lines tagged
   `kehillah_book_merchant`, and merchant-house gold rises.
6. After the UI steps, check error.log for tooltip floods.

## 12. Open questions for Daniel

- Are the price levels right relative to Seek a copy (common books cheaper, scarce ones dearer)?
- Should a poor haggle ever end the visit, or only worsen prices? The proposal says only worse
  prices.
- Should the 1.21 merchant check in slice 3 be researched now, or only after slices 1 and 2 are
  live?

## Addendum (2026-12-07): how slice 1 was built

Slice 1 follows sections 2–7, with these departures:

- **A house's ruler comes in person.** A merchant house does not send a separate factor; the
  specialist flag sits on the ruler, so a house keeps its reputation.
- **Travelling dealers also come when a house is in range** (30%,
  `kehillah_bm_travelling_anyway_chance`). Otherwise, wherever a merchant house exists, the
  specialists would almost never appear.
- **"Countinghouse" is the Kahal Room** (`kehillah_countinghouse_01`), the building that carries
  the old countinghouse key.
- **"In demand" is standing 8 or higher** in the buyer's rite (Authoritative, or canon). The
  standing scale has no "Essential".
- **No weighting by the dealer's home.** The stock is drawn evenly from the works the library
  lacks. A copy's origin is a randomly chosen library that holds the work; a copy that no library
  holds always counts as from afar. When either side has no known minhag region, the copy is not
  marked from afar.
- **Price factors are named, not numbered**, one line each in the Buy option's tooltip. The cost
  itself is the option's gold line.
- **Any Jewish holder of their own library** can be visited, so landed Jewish rulers with a temple
  library can be too. A sealed library is never visited.
- **Not built:** ledger news for an AI's rare purchase, and the "bought from" line on the book
  card.

Files: `common/scripted_effects/kehillah_book_merchant_effects.txt`,
`common/script_values/kehillah_book_merchant_values.txt` (all tunables),
`common/scripted_triggers/kehillah_book_merchant_triggers.txt`,
`events/kehillah_book_merchant_events.txt`, `events/kehillah_book_merchant_debug_events.txt`
(`.1`–`.5`), `localization/english/kehillah_book_merchant_l_english.yml`, and three files
generated by `scripts/kehillah_book_merchant.py` (standing reader, slot prices, book names). The
yearly hook is one line in `kehillah_lib_yearly_library_effect`.

## Addendum 2 (2026-12-07): paying from the communal chest

Daniel: buying books "can use the communal treasury and not just personal money". Dealer purchases
now pay from the communal chest (`kehillah_spend_communal_funds_effect`). A leader who wants to pay
himself moves gold into the Treasury through vanilla first; an own-purse toggle in the event was
tried and removed the same day at Daniel's word. The AI's limit is half its communal funds. The dealer is still
paid in gold. Seek a copy was moved to the communal chest at the same time; see
[book contracts and the demand for books](2026-12-07-book-contracts-and-demand.md) §9.

## Addendum 3 (2026-12-25): books as rows, prices in numbers

Daniel, on the live event: the option tooltips are "confusing/redundant", and the books should have
hoverable info like the Sofer's proposal. This replaces "price factors are named, not numbered"
above.

- Each book is a row under the text
  (`gui/event_window_widgets/event_window_widget_kehillah_book_dealer_offers.gui`): name, standing,
  state of the copy, price. Hovering the name opens the Library's card. Hovering the price shows what
  makes it up, in gold (`kehillah_bm_price_shown_<N>_value`, which sums to the price).
- A Buy option says only what it costs, that the copy joins the library, whether it is worn or
  fragile, and, on a contract delivery, that the dealer leaves after one sale.
- Closing a book search no longer prints a line for every withdrawn offer in an option's tooltip.
