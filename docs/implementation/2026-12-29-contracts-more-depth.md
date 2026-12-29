# Contracts: thirteen more scenes for the kinds that come most often

**Status:** built 2026-12-29 on branch `claude/contracts-1229`; source-checked and `scripts/test_kehillah_jobs.py` passes; xTiger reports nothing new; not played.

Adds to [taxes, accounts and goods](2026-12-27-taxes-accounts-goods-pass.md) and [the contracts polish](2026-12-29-contracts-polish.md). No new kinds and no new systems. Each part of a job had two or three scenes, so the third contract of a kind felt familiar.

## Which kinds come most

From `kehillah_ct_choose_work_effect`: eleven lines of equal weight, then changed by the community's style and by what it had before. What decides is how often a line is open.

- **News** has two lines (news and realm).
- **Goods** is open for almost any lord at peace.
- **Person** becomes **physician** (somebody is ill) or **steward** (war, or little gold); both are common.
- **Taxes** needs only our own overlord and decent Stability.

The other lines need a poet, a tied community, top Stability or a window of their own. So the trouble scenes are for goods, taxes, news, steward and physician. This is a reading of the weights, not a count from play.

## The scenes

They are drawn in `kehillah_job_draw_effects.txt` like the others: weight 100 (250 for a lord who remembers us), and 0.02 of that for years after it was seen. Who must be there is in `kehillah_job_can_<number>_trigger`. As before, scenes come only when the leader goes in person; somebody who is sent has one roll and a report.

| Scene | Part | Needs |
|---|---|---|
| 1192 A Tenth Is Missing | goods, trouble | not furs; in the lord's hall, his steward |
| 1292 The Coins Are Too Light | taxes, trouble | nothing |
| 1892 Not from a Jew's Hand | physician, trouble | a Christian or Muslim court chaplain who is not the patient |
| 1992 The Wrong Person Is Blamed | steward, trouble | a steward, and a courtier who is no councillor, relative or spouse of the lord |
| 2092 They Are Asking Who I Am | news, trouble | our contact, and a courtier of the ruler we ask about |
| 1133 Nobody Looks Inside | goods 3 | last work good; a steward |
| 1134 Every Bale Is to Be Opened | goods 3 | last work bad; a steward |
| 1814 Kept Outside the Door | physician 1 | last work bad |
| 1912 The Key to the Chest | steward 1 | last work good; a steward |
| 1913 They Remember the Last Time | steward 1 | last work bad; a steward |
| 1113 Another Buyer | goods 1 | the steward of whoever rules the market's county, if that is not our lord |
| 1215 The Collector Before Me | taxes 1 | the lord's steward; a county where we have not collected before |
| 1813 The Court's Own Physician | physician 1 | the lord employs a court physician, who is not the patient |

The rivals of the last three are characters of the game with that post. The court physician of 1813 then stays the physician of the house in the later scenes (`kehillah_job_folk`, with `kehillah_job_folk_kept` so that they do not vanish when the job ends).

## The memory of bad work

The mod kept only good work (`kehillah_job_well_once`, `_well_twice`). `kehillah_job_remember_effect` now also keeps `kehillah_job_badly_last` on our title for 25 years, for work below fair. The next fair or good job for the same lord removes it. A lord with both is treated as one who had bad work. The next offer says so too (`KehillahJobRemembers`). The text says "we", because somebody else or an earlier leader may have done that work.

## History

- **Weights (1192).** Pegolotti's handbook (about 1335-1343) gives tables comparing the weights of each city with those of others ([Wikipedia](https://en.wikipedia.org/wiki/Pratica_della_mercatura)). Al-Muqaddasi (985) lists the weights province by province ([Muslim Heritage](https://muslimheritage.com/al-muqaddasi-an-encyclopaedic-scholar/)). The public scale and the tenth are mine.
- **Clipped coins (1292).** England, 1278-79: Jews were arrested in numbers for clipping, and contracts asked for unclipped coin ([Medievalists.net](https://www.medievalists.net/2025/11/medieval-england-coin-clipping-scandal/)). I found nothing for Muslim lands. The scene accuses nobody by faith.
- **Jewish physicians (1892), Christian.** The Council in Trullo (692), canon 11, forbids medicine from Jews ([text](https://sourcebooks.web.fordham.edu/basis/trullo.asp)); Albi, in the 13th century, repeats it ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5275977/)). Much of this was ignored, and need was pleaded as an excuse ([Hektoen](https://hekint.org/2023/08/07/medicine-and-the-jews-in-the-middle-ages/)). I did not find the exception in a law; the leader says only that scholars "have allowed it in need".
- **Jewish physicians (1892), Muslim.** Lewicka, "Medicine for Muslims?" (ASK Working Paper 3, Bonn 2012): scholars of the Mamluk time warned against non-Muslim physicians and what might be in their medicines, but could not forbid them, since there were too few Muslim ones. Al-Dhahabi quotes Ibn Hanbal as allowing permitted drugs, but calling mixtures made by non-Muslims hateful. The quotations are mostly 13th century and later, so the scene is early for 867.
- **Rival collectors (1215).** A Geniza complaint of about 1096-97: a tax farmer in al-Minya, outbid by a group from Tyre ([T-S 13J14.14](https://geniza.princeton.edu/en/documents/3231/)). It shows rivals for a tax farm, not a steward who was passed over.
- **No source looked for:** two physicians at one bed (1813), the rival buyer (1113), and the scenes in the lord's house (1133, 1134, 1814, 1912, 1913, 1992). They rest on no particular custom.

## Tests from the console

With a job of the kind in hand: `event kehillah_work_debug.<scene number>`. If somebody it needs is missing, `debug.log` says so and nothing opens. `.78` and `.79` make the lord of the job in hand remember good or bad work; the tests of 1133, 1912 and 1134, 1814, 1913 set that by themselves.

## To look at in play

- 1192 in the market and again in the lord's hall: different text, options and background.
- 1814 and 1813 when the lord is the patient: the other text, and no second picture of the lord.
- 1992: after "say nothing", or a failed defense, the courtier is really gone from the court.
- 1813, then a later scene of the same job: the same physician is named; they are still at court when the job is over.
- Do a job badly, then look at the next offer of the same lord, and at the first scene of the new job.
- 1892 with a Muslim lord.
