# Fustat's leadership in 1066

**Status:** SOURCE BUILT 2026-11-29, Daniel's request; live check UNRUN. Supersedes, for Fustat only,
"the holder is left to the first confirmation unless research names him" in
[the Nagid spec](../spec/2026-10-30-the-nagid.md), section 13.

## What changed

| Character | ID | In 1066 |
|---|---|---|
| Yehuda ben Saadya | 9001341 (new) | Leads `d_kehillah_fustat` from 1065; Nagid, serving as physician |
| Mevorakh ben Saadya | 9001342 (new) | His brother; courtier, Chancellor seat |
| Eli ben Amram | 9002049 (was "Ali", already a courtier) | Previous leader, 1055-1065; courtier, Court Chaplain seat |
| Saadya | 9001340 (new) | The brothers' dead father, added to link them |

The placeholder leader Yosef (9001026) is removed. Arus (9002048) stays as Steward.
`kehillah_nagid.0091` now names Yehuda to the Fatimid office at the 1066 start; 1178 is unchanged (vacant).

## Evidence and estimates

- Yehuda: [Princeton Geniza Project](https://geniza.princeton.edu/en/people/yehuda-b-saadya-nagid/),
  first Egyptian Nagid, died 1077-1079. The source dates the office from 1062-1064; 1065 follows the Nagid spec.
- Mevorakh: [Princeton Geniza Project](https://geniza.princeton.edu/people/mevorakh-b-sa-adya),
  head of the Jews 1078-82 and 1094-1111.
- Eli: [Princeton Geniza Project](https://geniza.princeton.edu/en/people/eli-b-amram-ha-levi/),
  head of the Palestinian congregation in Fustat 1055-66, a judge from 1026, active to 1075.
  The title history treats him as Yehuda's predecessor over the whole community. That is a gameplay
  simplification: he led one congregation.
- **Estimated:** Saadya's dates; Yehuda's birth (1030); Eli's birth (1000) and death (1076);
  Mevorakh's birth (about 1040); all personality traits and education levels; Mevorakh's Rabbi trait.

## Live checklist (new 1066 game)

1. Fustat is led by Nagid Yehuda ben Saadya, with a portrait and a Quarter.
2. His court holds Mevorakh (Chancellor), Eli (Court Chaplain) and Arus (Steward); Mevorakh shows as his brother.
3. The title history shows Eli before Yehuda.
4. After about a week, al-Mustansir's realm shows Yehuda as Nagid serving as physician
   (only if Cairo is the Fatimid seat community); `debug.log` has `kehillah_nagid.0091`.
5. `error.log` shows nothing new naming `kehillah_fustat` or `kehillah_nagid`.
