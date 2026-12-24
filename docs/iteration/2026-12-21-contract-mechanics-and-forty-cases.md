**Status:** PROPOSAL, 2026-12-21, from Daniel's reply to the
[fifteen contract types](2026-12-21-contract-type-brainstorm.md) and the
[case review page](https://steinbeard.github.io/jewishcommunities/case-review/). The contract ideas are
Daniel's; the fits, cuts and case list are Claude's suggestions. Nothing here is approved for building.

# Contracts as mechanics, and forty Bet Din cases

## Contracts

**Superseded 2026-12-24** by [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md). The Bet Din half of this note stands.

Daniel wants each type to be a mechanic, not a single story. What the source shows today (read 2026-12-21, not
live-tested):

| Style | Daniel's idea | What exists |
|---|---|---|
| Merchants | Loans to rulers | `kehillah_loan_contract`, on vanilla 1.21 loans. The vanilla loan effects check no DLC, so no fallback seems needed. The contract itself needs the adventurer DLC, like all of ours. |
| Merchants | Tzedakah for a town in crisis or for the Land of Israel | A decision for local tzedakah and one for alms to a sacred site; crisis relief. No collection among communities. |
| Merchants | A risky voyage | `kehillah_invest_in_voyage_decision`: gold in, one result after two or three years, no choice between. |
| Merchants | Silk & Silver merchant contracts | Vanilla's are closed to us: they require a merchant government or a patrician. We would write our own versions. Never add `government_is_merchant`. |
| Merchants | Collect the lord's taxes | A council task, `task_kehillah_farm_revenues`, that runs by itself. |
| Scholars | A translation of a book you know | `kehillah_translation_contract`, Arabic or Greek into Latin; not tied to what you have studied. |
| Scholars | Hebrew lessons for a ruler or child | `kehillah_hebrew_tutor_contract`, three events; teaches no language or trait. |
| Scholars | Another community recruits you | Prototype only (`kehillah_favour_debug.1`). |
| Parnasim | Supply a physician, scholar or treasurer | Prototype only, physician (`kehillah_favour_debug.2`). |
| Parnasim | Information on a lord, or on the overlord | Nothing. |
| Parnasim | News of a distant realm through its Jews | Nothing. |

Suggested shape: each style stakes something different. Merchants stake gold, scholars what they have
studied, Parnasim their people and their good name. Suggested first three, one for each style: the lord's
taxes, the commissioned book, a person for the court.

Crises by style: raise the weight of a fitting incident in `kehillah_incident_director_effect` (the bonds for
merchants, the disputation and the Talmud trial for scholars), not the overall chance of an incident. The
disputation needs a Christian host and the year 1110 or later. A leader who has lent much is already the only one the
bonds can strike.

## The Bet Din

**The middle answer.** It was not removed. In nearly every case it reads "do something for now, and look into it".
The proof is shown right after the ruling, but the court never rules on it. Suggested rule: the parties bring the evidence
before the choice, still disputed, and every answer is a ruling. A few cases may truly adjourn, at a cost, and
come back for a second hearing.

**Forty to keep and rewrite.** The fifteen best are in bold.

2, **3**, **4**, 5, 6, **7**, **11**, 12, **13**, **14**, **16**, **18**, 21, **23**, 25, 27, 28, 29, 31, **32**, 33, 37, 42, 44, 52, 60,
61, **68**, 69, **74**, 79, 80, **100**, 105, **106**, 107, 109, **110**, 113, 114.

**Editing.** One plain text file for each case (`docs/cases/`), with an Edit link on its card that opens the file on GitHub, also on a
phone. A script checks the files and writes them into the game's localization. Numbers and script stay out of
those files. Set it up after the forty are chosen and the new form of the answers is settled, so nothing is edited twice.

## Later the same day

**The forty are approved** as the list to work from. Their first drafts are in a private Claude document that Daniel
edits; the game still has the old text and all 114 cases. The files in `docs/cases/` wait until he is done there.
In the drafts every answer is a ruling; cases 2, 14, 69 and 110 can adjourn, which needs a second hearing that does not
exist yet.

**Why Daniel no longer sees contracts** (source reading, not live-tested). They exist, but
`kehillah_has_task_contract_employer_candidate_trigger` asks that the holder of the community's county rank no higher
than count. In 1066 the holder of Worms also holds an empire title, so Worms can get none. In vanilla's 1066 history about
1,470 of 4,618 held counties have a holder of higher rank. Elsewhere the yearly pulse has a 40% chance of happening, and half of
those rolls are empty: at most about one offer in five years. Only the loan, translation, tutor and goods
contracts are offered this way. The book contract starts from the Library; the favor contracts are debug only.
