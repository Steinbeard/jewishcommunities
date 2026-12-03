**Status:** PROPOSAL FOR DANIEL'S REVIEW, 2026-12-01. Not implemented. Daniel asked how traders and other work outside community jobs should count, whether the settling-in grace mechanic should stay, and whether job experience should transfer between job families, into lifestyle traits, or use the Silk & Silver artisan mechanic. This doc answers those questions with recommendations. It would amend the experience, grace and hardship sections of [the employment rebuild](2026-11-29-employment-economy-rebuild.md). The UI is covered separately by [the side panel addendum](2026-12-01-workplace-side-panel-addendum.md).

## 1. Where the system stands now (from source)

- **Who counts as without work.** Able adult residents (`kehillah_business_worker_trigger`) who hold none of the 65 community jobs, minus anyone inside the 180-day `kehillah_employment_arrival_grace`.
- **Hardship.** Each counted person costs 6 Affluence (`kehillah_employment_hardship_value`). Funded employment adds up to 120 Affluence through `kehillah_employment_security_value`, in proportion to the share employed.
- **Grace.** Newcomers, people coming of age, and the whole starting population get 180 days of grace. That is the only reason a fresh Worms, with 19 able adults and 0 jobs filled, does not open with about 114 points of hardship.
- **Experience.**
  - Each person keeps a separate 0–100 experience for each job, and keeps it when they leave.
  - Every quarter in the job adds 2, plus up to 2 from their main skill, +1 Diligent, +1 suitable temperament, −1 Lazy and −1 Impatient. The total is bounded between 1 and 6.
  - Experience adds 0.3 aptitude per point, up to +30. Aptitude sets output from 0.5× to 1.25×.
  - The stages are Novice (0–31), Experienced (32–79) and Master (80+).
  - Starting a new job seeds 25% of the person's best experience in the same family, capped at 20, once.

## 2. Replace grace with a tolerated share (recommended)

Remove the visible "settling-in grace period" status and its 180-day timer, and replace them with two changes:

- **Tolerance.** Hardship counts only unemployment above a tolerated share of able adults: `max(2, 25% of able adults)`. Normal churn costs nothing, with no per-person timer and no status to explain. A wave of arrivals, a war or lost premises still shows up as real hardship.
- **A staffed start.** At game start, and when a community is founded, staff existing vacancies once from the residents, using the same rules as the AI's `kehillah_employment_auto_staff_effect`. In 1066 these people had trades, so a fresh community should not open fully unemployed.

At Worms that gives 20 jobs for 19 able adults. Most residents would start employed, and the player begins by adjusting assignments, not filling twenty empty rows.

*Alternative if you'd rather keep the opening as a choice:* tolerance alone, with no auto-staffing. A fresh Worms would then open at about (19 − 5) × 6 = 84 hardship until the player appoints people, which is a strong push but readable.

## 3. Work that isn't a community job

**Engine limit:** a character belongs to exactly one court. A resident who takes a post with a host ruler, or with a Silk & Silver merchant company, leaves our court and stops being a resident. So the work divides in two.

### Work from home, counted as working

These people stay residents and stop counting as unemployed. None of them is a court position, so none is capped by building slots.

| Occupation | How someone gets it | What it gives | Experience |
|---|---|---|---|
| **Trader** | A character interaction from the leader ("Set up as a trader"), with a cooldown; needs Stewardship 8+ or Merchant | Income tied to the county's market (the trade-market readers the supply values already use) | Merchant, caravaneer track |
| **Moneylender** | Automatic: any resident who is the creditor on an active vanilla loan (`story_cycle_loan`) | The loan's own interest; no extra wage | Merchant, creditor track |
| **Student** | Automatic while attending the yeshiva or kollel (existing study activity or variable) | Greatness through existing study systems | Learning |
| **Apprentice** | Automatic for adults aged 16–19 who live with a household working in a trade, or assigned via an interaction | No income; experience seeds the master's job at 50%, capped 30 | Job experience |

A character modifier ("Trader", "Apprentice") makes each status visible on the character card. The overview's Working tile would count them, with a tooltip line like "including 2 traders and 1 moneylender".

### Members abroad (later, larger)

A resident who takes a host-court or merchant-company post (S&S associate posts such as Partner, Translator and Market Agent suit Jewish agents historically) leaves the count entirely. A community record of "our people abroad" could later give remittances, or easier access to that court. This needs its own design pass and is out of scope here.

### Already handled

- Dependents (adults unable to work) are already excluded.
- Officers and the leader hold court positions and count as working.

## 4. Experience: transfer, lifestyle traits, and S&S artisan

- **Within a family:** raise the seed from 25%/cap 20 to **40%/cap 30**.
- **Across families: no transfer.** A Master Dyer should not start as a half-trained scribe.
- **Into vanilla lifestyle traits: yes, one way, only at Master.**

  | Job family | Trait experience |
  |---|---|
  | Market, Funduq, brokers | Merchant, caravaneer track |
  | Craft Row | Merchant, artisan track |
  | Bankers' Row | Merchant, creditor track |
  | Rofe | vanilla Physician |

  Reaching Master grants the trait if it is missing; staying at Master adds a little track experience each year. Merchant is a fame trait with +1 Stewardship and an opposite (merchant associate), so granting it at Novice would flood courts.
- **Back into jobs:** a character with the matching trait gets +10 aptitude in those jobs. A Merchant trader or a Physician is better from day one.
- **S&S artisan mechanic: use the trait track, not the company purpose.** In Silk & Silver, artisan is both a merchant company purpose law (`company_purpose_artisan`) and the artisan track of `lifestyle_merchant`. The law needs the merchant government, which this mod has ruled out: the Kehillah government has crashed before, and `government_is_merchant` reaches about 40 systems (see [the trade DLC spec](2026-11-19-trade-dlc-lending-goods-and-districts.md)). The track's bonuses (lifestyle experience, domicile prestige, trade expertise) mostly matter to merchant companies, so for us it is a badge and a small aptitude bonus. It is not an engine.

## 5. Order if approved

1. Tolerance and the staffed start. Small and contained; remove the grace status and the UI line.
2. Experience: the larger family seed, plus lifestyle traits at Master, with the trait aptitude bonus.
3. Moneylender (nearly free, using existing loans), then Trader and Apprentice, with the overview tooltip.
4. Members abroad: separate design.

## Questions for Daniel

- Tolerance plus a staffed start, or tolerance only?
- Should Trader be granted by the leader, or chosen by the AI and the resident on its own?
- Is Master the right threshold for granting Merchant, or would you rather the trait come only from vanilla lifestyle play, with jobs adding track experience to characters who already have it?
