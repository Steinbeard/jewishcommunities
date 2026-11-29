# Communities from Ibn Daud's Epilogue, Almohad losses, and 1178 England

**Status: BUILT 2026-11-28 at Daniel's request. xTiger: no new reports except the usual `_article`
tips. Not live-tested; the checklist is at the end.** This extends
[the 2026-11-15 roster build](2026-11-15-spike-roster-communities.md) and
[the Karaite seats](2026-11-15-karaite-community-seats.md). It also closes Denia's open loss
question from [the spike](../research/2026-11-14-sefer-haqabbalah-and-benjamin-community-spike.md) §9.

## Source

Gerson Cohen's edition (*The Book of Tradition*, 1967), read through archive.org's search-inside
text. Line numbers below are Cohen's. This is the first time the Ibn Daud text itself was checked.
The 2026-11-14 spike worked from general knowledge.

What the Epilogue names:

| Lines | Content | In the mod before this build |
|---|---|---|
| 22–28 | Rabbanite communities run west to east: **Salé** at the edge of the Maghreb; Ifriqiya; Egypt; the Holy Land; Arabia; Iraq; Khuzistan; Fars; "Dedan" (Cohen: probably India); Jurjan; Tabaristan; al-Daylam; the Khazars as far as the Volga | Salé missing. The rest are covered by region, or are provinces rather than towns. |
| 29–31 | Khazar descendants met in Toledo, who keep Rabbanite law | Flavor only |
| 32–36 | The islands of the "Greek sea" from Venice (?) and Genoa (?) to Constantinople; the Slav lands; Togarma; France; Apulia; Messina (?); Sicily; Lombardy to the Rhône; Spain | Covered: Constantinople, Thebes, Salonica, Prague, the French seats, Bari, Otranto, Palermo, Provence. Cohen marks Venice, Genoa and Messina as doubtful readings. |
| 38–40 | The only Karaites: **"one city in the Maghreb, in the desert, by the name of Werejlan"**, and a few in Egypt and the Holy Land | **Werejlan (Ouargla) was missing.** This is the Karaite community Daniel asked about. Cohen cites Hirschberg on its renown. |
| 47–122 | Karaism in Castile: Abu'l-Taras, Joseph ibn Ferrizuel driving the Karaites from every stronghold but one, and Judah ibn Ezra suppressing them for good under Alfonso VII ("dwindling steadily") | Consistent with the existing roster: Talavera is Karaite in 1066 only. |
| 70–75 | Alfonso VII takes **Calatrava** in January 1147. The Almohads "wiped out every remnant of Jews from Tangiers to al-Mahdiya" (compare VII.463: "from Silves to al-Mahdiya") | Calatrava missing |
| 88–107 | Judah ibn Ezra is set over Calatrava, "the city of refuge for the exiles", and forwards the refugees to Toledo | Calatrava missing |

From chapter VII (not the Epilogue): Ibn Jau's jurisdiction ran "from **Sijilmasa** to the river
Duero" (VII.121). Saadia's circular letter is addressed to Córdoba, Elvira, Lucena, **Pechina**,
Calsena, Seville and Mérida (VII.304).

## What was built

| Community | County | 1066 | 1178 | Generator |
|---|---|---|---|---|
| Ouargla (Karaite) | `c_wargla` | representative | representative | Karaite |
| Sijilmasa | `c_sijilmasa` | representative (tier 2) | lost about 1146 to the Almohads | spike |
| Salé | `c_gharb` (barony `b_sala`) | representative (tier 1) | lost about 1146 | spike |
| Almería | `c_almeria` | representative (tier 2) | lost 1157 | spike |
| Calatrava | `c_calatrava` | — | representative (tier 1), founded 1147 | spike |
| Denia | (existing) | (existing) | **now recorded as lost in 1172** | hand edit |
| Norwich | `c_norfolk` | — | representative (tier 2), founded 1135 | spike |
| Lincoln | `c_lincolnshire` | — | **Aaron of Lincoln** (about 1123–1186) (tier 2) | spike |
| Oxford | `c_oxfordshire` | — | representative rabbi (tier 1), 1141 | spike |
| Winchester | `c_hampton` | — | representative (tier 1), 1148 | spike |
| Gloucester | `c_gloucestershire` | — | representative (tier 1), 1159 | spike |
| Cambridge | `c_cambridgeshire` | — | representative (tier 1), 1159 | spike |
| Northampton | `c_northamptonshire` | — | representative (tier 1), 1159 | spike |
| Bury St Edmunds | `c_suffolk` | — | representative (tier 1), 1170 | spike |

**Totals:** 1066 has 60 held titles (was 56). 1178 has 68 (was 58).

**New character IDs:** 9001253–9001254 (Ouargla) and 9001260–9001271 (the rest).

**Other changes:**
- The new losses are in `kehillah_community_history_effects.txt`, gated on their own dates.
- New tier-1 entries are in `kehillah_start_eminence_effects.txt`.
- Rows LC020–LC023 are in `docs/data/kehillah-lost-communities.csv`.

**Spain and the Maghreb in 1178 after this build:** Fez, Sijilmasa, Salé, the Qal'a, Mahdia,
Córdoba, Lucena, Granada, Seville, Málaga, Almería and Denia are all ash. Djerba and Ouargla
remain; both are explained below. Everything in Christian Spain survives.

## Choices made without asking

All of these are reversible.

- **England.** The Pipe Roll *donum* of 1159 is the anchor for most of the English founding
  years. It is from general knowledge, not checked against the roll in this session. It names
  London, Norwich, Lincoln, Cambridge, Winchester, Thetford, Bungay, Oxford, Gloucester and
  Northampton. Oxford's 1141 and Winchester's 1148 come from earlier mentions. Bury rests on
  Jocelin of Brakelond's account of Jews under Abbot Hugh, who died in 1180. Each county holds
  only one community, so:
  - Thetford is folded into Norwich (both are in `c_norfolk`).
  - Bungay is folded into Bury (both are in `c_suffolk`).
  - Stamford is folded into Lincoln (both are in `c_lincolnshire`).
  - Bristol is folded into Gloucester (both are in `c_gloucestershire`).

  The Norman-conquest founding of Lincoln and Norwich is gated to dates before 1090, so it cannot
  duplicate these seats.
- **Aaron of Lincoln is the only named English holder.** No other leader is well enough attested
  as a community head. Jurnet of Norwich is a candidate if Daniel wants one. London and York were
  left unchanged.
- **Salé ends in 1146,** although Ibn Daud still lists it in 1161. He also says every Jew from
  Tangier to al-Mahdiya was wiped out, which contradicts that listing. Cohen thinks the list is
  stale or describes covert survival. Salé can be moved into 1178 if Daniel prefers the
  Epilogue's own word.
- **Ouargla is seated in both bookmarks.** Ibn Daud attests it in 1161. It sat outside firm
  Almohad control, and Cohen cites it as a renowned Karaite community. The 1066 date is a
  back-projection.
- **Djerba stays in 1178** on the community's own survival tradition, as before. It is the one
  Ifriqiyan seat that contradicts Ibn Daud's "to al-Mahdiya".
- **Not seated, because Ibn Daud gives them as boundary markers or regions, not communities:**
  Silves, Tangier, Jurjan, Tabaristan, al-Daylam, Fars, Venice, Genoa, Lombardy and the Khazar
  Volga. Messina is a doubtful reading in Cohen's edition. It is still on the spike's
  second-tier bench, from Benjamin.
- **Bari (razed in 1156) is unchanged.** That remains an open question in the spike.

## Live checklist (Daniel)

1. **1066:** boot. `error.log` should have nothing new from the `kehillah_spike_*` or
   `kehillah_karaite_*` files. The ledger should list Sijilmasa, Salé, Almería and Ouargla, and
   the Ouargla holder should show the Karaite rite.
2. **1178:** Norwich, Lincoln (Aaron), Oxford, Winchester, Gloucester, Cambridge, Northampton,
   Bury, Calatrava and Ouargla should be present.
3. **1178, Jewish Communities map:** Sijilmasa, Salé, Almería and Denia should show as ended
   under the Almohads, with the existing Almohad cause line.
