**Status:** built 2026-12-08, xTiger-checked, not yet live-tested.

# Kehillah text on the Iranian Intermezzo intro screen

## Decision

Daniel asked whether the Gaon of Sura should be an interloper in the Iranian Intermezzo (867 start).
Answer recorded here: **yes, keep him an interloper.** Vanilla makes a participant whose culture
and faith are not on `persian_struggle`'s lists an interloper; bavlim and Judaism are not on them,
which matches history (the academies lived inside the Abbasid crisis without contending for it).
Participation also gives him the struggle panel, which explains the renown effect of
[2026-12-05-yeshiva-academies-and-reach.md](../spec/2026-12-05-yeshiva-academies-and-reach.md) §6.
Making Jews "involved" would need an override of the vanilla struggle file and would hand a
landless community the bonuses of rulers fighting over the Caliphate.

What was wrong was the intro screen's wording: vanilla's text for an ambitious ruler ("carve our
name into the annals of history").

## Build

`fp3_struggle.0051` picks its second paragraph by phase, side trait and involvement. The five keys
that can show for a non-caliph (`.desc.supporter`, `.desc.detractor`, `.desc.involved`,
`.desc.interloper`, `.desc.stabilization_actor`) are replaced in
`localization/english/replace/kehillah_persian_struggle_intro_l_english.yml` by
`[ROOT.Char.Custom(...)]` calls defined in
`common/customizable_localization/kehillah_persian_struggle_custom_loc.txt`:

- `is_kehillah_leader_trigger = yes` → `kehillah_persian_intro_unrest` or
  `kehillah_persian_intro_stabilization`;
- anyone else → a verbatim copy of vanilla's text (`kehillah_persian_intro_vanilla_*`), so landed
  rulers, Jewish ones included, see no change.

The text is flavour only; it names no effects (see the "no effects in loc" rule).

## Known xTiger report

`unknown datafunction Mostaza` on the copied vanilla interloper text: tiger cannot follow the
event's saved scope into a custom-loc key. Vanilla custom loc does the same (e.g.
`coronation_events.1024.desc` uses the saved scope `foreign`), so this is a false positive.
Confirm live.

## Live check (for Daniel)

1. 867 start as the Gaon of Sura: the intro shows the Kehillah paragraph, no blank text, no new
   `error.log` lines.
2. 867 start as any landed interloper (for example a Christian or Jewish ruler in the region): the
   vanilla interloper paragraph shows with the Caliph's name filled in.

## Open question, not acted on

The screenshot showed the **detractor** paragraph, so the Gaon carries `fp3_struggle_detractor`
(assigned by the struggle's join logic). A side trait sets a Gaon against the Caliph, which is odd
for an academy head. Whether Kehillah leaders should be kept out of the side traits is a design
call left for Daniel.
