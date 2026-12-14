# Book contracts and the demand for books

**Status: PROPOSAL, NOT BUILT — 2026-12-07; section 7 BUILT 2026-12-08 (see the addendum at the end), live test unrun.** Requested by Daniel on 2026-12-07, after slice 1 of
[book merchants](2026-12-07-book-merchants.md) was built. He asked to make book buying two-way,
through contracts that merchants and adventurers see as contracts, and to model why a community
wants a common or an obscure book. This document **supersedes section 9 (slice 3, player
merchants)** of the book-merchants spec. Slice 1 (dealer visits) stays, and becomes the fallback
here. Slice 2 (redeeming looted books) is unchanged. **Section 7 was decided by Daniel on 2026-12-07**
(the section records his decisions and the proposed details). Daniel approved the full contract flow on 2026-12-09 ("Please complete the whole contract flow"). ROADMAP stays authoritative for status.

## 1. What was checked, 2026-12-07

These are findings from the installed 1.21.1.1 game files, read from source and not tested live.

- **Merchants are in the game without Silk & Silver, as far as script shows.** The historical
  merchant houses and their landless titles carry no DLC condition:
  `history/characters/gdp_starting_merchants.txt` (about 260 entries with a Jewish faith, such as
  a Gaon family of Thessalonika in 867) and `history/titles/03_starting_merchant_families.txt`.
  `merchant_government` itself has no DLC gate. In `on_action/game_start.txt`,
  `has_gdp_dlc_trigger` wraps only the extra setup: their gold, company trade goods, and
  Guelphs and Ghibellines. Nothing found removes or converts merchants without the DLC.
  **Not settled from script:** any engine-level gate, and whether a merchant has a contract
  window without the DLC. One live check settles both: start with Silk & Silver disabled and count
  the `merchant_government` rulers through `ck3_script`.
- **How AI takes contracts.** No general AI scoring exists. A contract type's `weight` only
  decides which type is generated in an area. AI adventurers pick a random valid contract in
  script (`random_available_task_contract` in
  `07_dlc_ep3_story_cycle_adventurer_ai_scripted_effects.txt`); reward plays no part. AI
  merchants' luxury contracts are created for one merchant and accepted at once in script
  (`manage_new_luxury_contract_effect`). **So the AI side is ours to script.**
- **The adventurer range** is `ADVENTURER_DISTANCE_RESTRICTION = 22500` (squared distance from the
  camp to the contract's location).
- **Lesson from our own loan contract** (ROADMAP, 2026-09-29): if `valid_to_continue` is false at
  any moment during the chain, the engine voids the contract silently. Every new contract needs a
  live run through its whole chain.

## 2. The shape

There are two routes to new books, and each has a job:

| Route | Who decides what comes | When | Built |
|---|---|---|---|
| **Dealer visit** | the dealer: you take it or leave it | when he chooses to come | slice 1 |
| **Book contract** | the community asks, and the taker brings a choice | when the community asks | this document |

Being a merchant or an adventurer gains a trade: finding and carrying books for the Jewish
communities, with events and real gold.

## 3. Posting a notice (the community's side)

- **A decision, "Seek Books Through Merchants",** opens an event. The leader sets a **budget**
  (modest, generous or lavish, scaled from Seek a copy's purchase price) and an optional
  **leaning**: something in demand, something rare, something for the yeshiva, or no preference.
  The leaning weights the haul (§5); it never names a single book.
- **The budget is held when the notice is posted.** It comes from the communal chest; §9 covers
  paying from the leader's own purse.
- **One open notice per community.** A notice lasts **2 years**, then expires.
- **Who sees it:** the contract is offered to the nearest merchants (within
  `squared_distance_large`, Jewish houses first) and to adventurers within the vanilla adventurer
  range. Its location is the community's seat province. `travel = yes`: the taker comes to us.
- **The status line:** a single row in the Books page's existing "Copyists at Work" area shows the
  notice, its budget and how long it has left. Once taken, it shows the taker and that he is on his
  way. No new window.
- **The AI** posts notices the same way, through the same decision. When and with what leaning
  come from the demand model (§8).

## 4. The taker's side

A player merchant or adventurer sees the contract in vanilla's contract list as "Find books for
the Kehillah of Worms", with the budget as the reward.

1. **Accept.** The contract starts and the taker is told what the community leans toward.
2. **The search:** one or two events, following vanilla's luxury-contract chains. Each offers a
   lead with a skill test (a `duel` or skill check, so the odds show in vanilla's tooltip):
   - a dead scholar's estate sale (Learning);
   - a looter or pawnbroker who doesn't know what he has (Stewardship, or Intrigue to cheat him);
   - a monastery or court that wants Hebrew books gone (Diplomacy);
   - copying a book yourself at a library on the way (Learning, slower).

   Each result adds to the **haul quality** (poor, fair, good, excellent).
3. **The honest or dishonest choice**, from the translation contract: deliver what you found, or
   pass off a worn copy as sound, or a forgery as genuine, for more money. There is an Intrigue
   check against the leader's Learning at delivery, and a later chance to be found out (opinion,
   a cherem risk for a Jewish taker).
4. **Delivery:** the taker travels to the community. The leader chooses from the haul (§5). The
   taker is paid what is spent and gains prestige by haul quality. If the leader buys nothing, the
   taker gets a small finder's fee from the held budget, and the rest is refunded.

**An AI taker's search is rolled in script.** Its odds come from the taker's skills and whether
he is a book specialist (slice 1's `kehillah_book_dealer` flag); there is no event. An AI accepts
an offered notice with a chance that rises with nearness, a Jewish faith, Stewardship, and the
budget compared with his gold.

## 5. What arrives: the haul

- The leader is offered **2 to 4 books**: more for a better haul, fewer for a poor one. **Never a
  book the community already owns**, and never one banned in its rite.
- **Each book is drawn with a weight.** The main term is how many libraries in the buyer's minhag
  region hold it; libraries elsewhere count for less. A poor haul draws only from common regional
  books. A good one reaches further: other regions, and Scarce works. An excellent haul may hold
  one rare find, a work no registered library holds.
- **Missing foundational works come first** (Daniel, 2026-12-07). A work the buyer's rite ranks
  Foundational or higher that the library lacks gets a large weight multiplier, so a haul usually
  includes one when the region holds it. The same rule applies to slice 1's dealer visits.
- The **leaning** multiplies the weights: in-demand works, rare works, or works the yeshiva
  teaches.
- **The price** of each book uses slice 1's formula (rarity, demand, condition, origin). The
  taker's haggle replaces the dealer's: a player taker's result sets it, an AI's is rolled.
  Condition comes from haul quality.
- **Paying:**
  - a book within the budget is paid from what is held;
  - a book above it asks for the extra from the communal chest ("pay extra for a better book");
  - a leader who wants to pay himself moves his own gold into the Treasury first, through
    vanilla's own transfer; there is no separate own-purse option;
  - the unspent rest is refunded.

## 6. When nobody comes

When a notice expires untaken, or its taker dies, is imprisoned or gives up, the community gets
the **fallback**: the library's own travelling dealer from slice 1 arrives with a **thinner
haul**. He brings 2 books, worse condition, no rare find, and only common regional works. The held
budget pays as above. The fallback reuses slice 1's one travelling dealer per library, so no new
character is made for each notice. If the community buys nothing, the budget is refunded in full.

## 7. Keeping books on the shelf, and Seek a copy (DECIDED 2026-12-07, BUILT 2026-12-08)

Seek a copy's remaining job was reliability: worn foundational books must be replaceable. Daniel
decided on 2026-12-07 to spread that job over the pieces below, rather than adding a "re-copy"
decision. The numbers are proposals to tune.

### 7.1 The sofer mends books on his own

The **Master Copyist** post (the copyists trade: Sofer's Room II, or the Beit Midrash's Copyists),
when filled, mends books each year by itself, as part of the yearly wear pass:

- He restores a **yearly budget of life** spread over the most worn held copies, foundational works
  first. The budget scales with his aptitude, about **8 to 20 years of life a year**.
- That is **deliberately less than a large library loses.** Forty copies wearing 1 a year (two
  thirds of that with a Sofer's Workshop) lose 27 to 40 years of life a year, so a sofer slows decay
  but cannot stop it alone. A small library he can keep sound.
- It costs nothing beyond his post: his wage is the price.

### 7.2 An event when a copy is failing

When a copy turns **Fragile**, the leader gets an event instead of today's message, "The binding
of [work] is failing", with two options:

- **Mend it** from the communal chest (today's mending cost, halved with a Sofer's Workshop);
- **Let it be**: it goes to the genizah when its life runs out, as now.

The Library's Repair button stays for mending at any time. Fragile only, not Worn, to avoid one
event per book per decade. The AI keeps mending fragile books in script.

### 7.3 Copying on a visit, made easier to find

The Yeshiva Visit already lets the traveller copy a work home lacks
([V49](v49-yeshiva-visit-from-the-library.md)). It is hard to discover. Proposed:

- The **Missing Foundational Works** notice says that a missing work can be copied on a visit to a
  community that holds it.
- In the library, a missing foundational work's card puts **Travel to copy** at the top, with the
  nearest holder first.
- **Plan a Yeshiva Visit** suggests a missing foundational work first, before other works the
  library lacks.

### 7.4 Merchants bring what is missing

Hauls and dealer stock favour missing foundational works (§5).

### 7.5 Seek a copy becomes an unlock

Seek a copy stays as it is (all routes, paid from the communal chest), but only for a community
that has earned a network of correspondents. Proposed gate: **either** the leader has the
**Scholarly Circles** perk, **or** the **Keeper of Books** office (Book Room) is filled. Without it,
the Library's acquisition page explains what unlocks it and points to visits and merchants. The AI
acquisition decision follows the same gate; ungated AI communities post notices (§3) instead.

## 8. Why a community wants a book: the demand model

Most of what a book does already exists (see [the sefer redesign](2026-11-08-sefer-system-redesign.md)
§3.4–3.6 and §4.1). This section names the existing pulls, adds a few, and makes the AI's choices
follow them.

### 8.1 Why a common book

- **Library worth:** Greatness counts distinct works weighted by standing, up to a cap.
- **The Bet Din:** citing well-regarded works makes rulings stronger.
- **The yeshiva:** fame counts the higher-standing works.
- **Piety from study,** scaled by standing.
- **The missing-foundations penalty** for books the rite ranks Foundational.
- **It is safe:** no zealot's displeasure.

### 8.2 Why an obscure book

- **Taste:** the work argues for the leader's personal tenets. A rationalist wants philosophy; a
  pietist wants the Hasidei Ashkenaz.
- **Novelty (new):** mastering a work no library in the region holds gives a stronger writing
  Insight. Some historical Great Works already need particular books.
- **Being the source (new emphasis):** a community holding the only regional copy becomes a
  destination for library journeys and copy commissions, which bring fees (already paid to source
  holders), fame and the book's reception.
- **A yeshiva's teaching focus.**
- **The cost:** a contested work costs Piety and the opinion of zealous rabbis, and may be banned
  later.

### 8.3 What keeps the spread realistic

- **Diminishing returns on the common core.** Once the core is held, more common books add little
  to library worth because of the cap. Further value comes only from taste, so the core is still
  bought first (cheap and needed), and then leaders diverge.
- **Taste comes from the leader.** The AI's leaning and its pick from a haul weigh five terms:
  standing (conformity), need (missing foundations, the yeshiva's focus), tenet match (taste),
  rarity (prestige-seeking) and price (thrift). Their weights come from the leader's personal
  tenets and traits (scholarly, zealous, ambitious, greedy, content) and the yeshiva's focus. The
  pick is weighted random, never the single best option, so communities differ.
- **No one is pushed toward obscure books.** Rare works cost more, add less library worth, cannot
  strengthen rulings until they climb, and carry risk.

### 8.4 How books rise and fade

- **Rising.** Each purchase adds a library copy, which is reception, which raises standing. Prices
  fall as a book becomes common, so popular works snowball, as they did historically. Obscure
  works grow through leaders whose taste favours them and through rare finds.
- **Fading.** Wear and the genizah remove copies, the existing decay lowers standing when nobody
  acquires or reads a work, and hauls are drawn from regional holdings, so a book nobody
  re-copies drops out of supply.
- **Lost.** When a work's last copy is gone, it becomes lost and can return only as a rare find.
  This is the first build of the extant / attested / lost distinction in
  [sefer discovery](2026-11-15-sefer-discovery.md).
- **Tuning** needs a long soak test, logging how many libraries hold each work by decade, as the
  standing system already requires.

## 9. The communal treasury

Built 2026-12-07 with this proposal (Daniel: buying books "can use the communal treasury and not
just personal money"):

- **Dealer visits (slice 1)** pay from the communal chest, through
  `kehillah_spend_communal_funds_effect`. AI communities spend at most half their communal funds.
  A leader who wants to pay himself moves gold into the Treasury through vanilla first. (A brief
  own-purse toggle in the event was removed the same day at Daniel's word.)
- **Seek a copy** (all three routes and the distant network) now pays from the communal chest,
  and a source community's share goes to its chest
  (`kehillah_receive_communal_funds_effect`). The AI acquisition decision checks communal funds.
- **Contracts (this document)** hold the budget from the communal chest.

## 10. Build order once approved

**2026-12-08 flow amendment (Daniel: "Could you implement this?"):** an ordinary
requested-dealer route now bridges the scholarly unlock, with a Library alert
destination and hidden scholarly actions until unlocked. It reuses dealer visits
and has no upfront payment; the native contracts and budgets below remain proposed.
See [implementation and explicit scope](../implementation/2026-12-08-book-acquisition-flow.md).
This supersedes section 7.5's greyed-out acquisition-page presentation.

1. The live check from §1 (merchants without the DLC).
2. The contract type, posting decision, status line, AI offering and acceptance, and the expiry
   fallback (§3, §4 without the search events, §6). The haul (§5) uses slice 1's stock code with
   regional weighting.
3. The search events and the honest-or-dishonest choice (§4).
4. The demand model (§8) for AI leanings and picks, the novelty Insight, and the lost state.
5. §7: the sofer's mending, the Fragile event, the clearer visit route, and the Seek a copy
   gate. The foundational weighting for dealers (§5) can come earlier, as a small change to
   slice 1.
6. A long soak test of the spread (§8.4).

Each step gets xTiger, a debug event, a live run through the contract's whole chain, and a test
log, per the repo's testing rules.

## Addendum 2026-12-08: section 7 as built

Daniel said "Yes, build it" on 2026-12-08. Source-built and xTiger-clean (no report on any touched
file); live test unrun, see
[the checklist](../testing/2026-12-07-book-merchants-test-checklist.md), steps 14-22.

- **7.1 The sofer's mending.** `kehillah_lib_after_wear_effect`
  (`kehillah_library_condition_effects.txt`) runs after the yearly wear pass. With
  `kehillah_employment_copyists_staffed_trigger`, the holder's budget is
  `kehillah_lib_copyist_mend_budget_value` (8 + aptitude × 0.12, 8 to 20 years of life). The
  generated `kehillah_lib_copyist_mend_effect` spends it in four passes: fragile foundational,
  fragile, worn foundational, worn. Each copy gets at most 10 a year
  (`kehillah_lib_copyist_mend_per_copy_value`), never past the full span, and at most one mending a
  year. Its condition then follows its life back up. The library keeps `kehillah_mend_count`. There
  is no message for the mending (a yearly one would be noise); the copy's years left show it.
- **7.2 The Fragile event.** `kehillah_library_condition.0001` (new file
  `events/kehillah_library_condition_events.txt`) replaces the "A Book Falls Apart" message for
  human holders. Copies that turn fragile during the pass go on `kehillah_lib_newly_fragile`; the
  copyist's mending strikes any he saves. One event a year names one book and the count. "Send for
  the bookbinder" mends them all from the communal chest (`kehillah_lib_pay_and_repair_effect` per
  copy, so the usual cost and Sofer's Workshop discount) and is greyed out unless the chest covers
  all of them; the Library's Mend button still mends one at a time. The AI's own mending in the
  wear pass is unchanged. The old message's loc keys stay, unused.
- **7.3 The visit route.** The Missing Foundational Works notice now says a missing work can be
  copied on a Yeshiva Visit or bought from a dealer. Plan a Yeshiva Visit
  (`kehillah_learn_torah_journey.0010`) suggests a missing foundational work first
  (`kehillah_journey_offer_foundational`), even one the leader has mastered, since canon may be read
  again. **Not built:** putting Travel to copy at the top of a missing work's card in the Library;
  that is a GUI change left for a later pass.
- **7.4 Dealers.** `kehillah_bm_fill_foundational_slot_effect`: for a Kehillah leader, with
  `kehillah_bm_found_first_chance` (75%), slot 1 is drawn from the notice's missing foundational
  works (its first five, in catalog order) that another library holds. The slot code was refactored
  into `kehillah_bm_accept_pick_effect`. Contract hauls do not exist yet; they should reuse it.
- **7.5 The gate.** `kehillah_lib_seek_copy_unlocked_trigger`: a Kehillah leader needs the
  Scholarly Circles perk or `kehillah_office_librarian_position` employed. It is on every per-work
  Seek a copy action and on Acquire a Foundational Work (a player-only decision). The acquisition
  page still opens, so the greyed-out button can explain the unlock. **Departures, for
  conservatism:** landed Jewish rulers are not gated (they have no Keeper of Books office); the AI's
  `kehillah_acquire_torah_work_decision` is not gated until contracts give the AI another route.

## Addendum 2026-12-10: one taker, one copy

Daniel, 2026-12-10: "only be able to buy one book, and only one person should be able to respond
to your open contract." Built, not yet live-tested:

- **One taker.** AI candidates no longer accept the moment their offer is made. After every
  offer exists, `kehillah_bc_offer_effect` lets at most one AI accept; the accepting contract
  invalidates the rest, as before. A player's offer is still a message they may accept.
- **One copy.** A contract delivery ends after one purchase (`kehillah_bm_after_buy_effect`);
  the AI's settle loop stops after one too. The buy option says so (`kehillah_bc_one_copy_tt`).
  Unspent escrow is refunded through the existing settle step. Ordinary dealer visits still
  sell several books.
