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

## Sides (added 2026-12-09)

**Problem.** Vanilla's `on_join` gives every participant a side trait: supporter only to the Caliph
and his Sunni subjects, detractor to everyone else. So every Jewish leader in the region, the Gaon
of Sura included, started as an opponent of the Caliph. That reverses history: the Exilarch and
the geonim depended on caliphal recognition and an orderly Baghdad, and a generation later Jewish
court bankers financed al-Muqtadir's government.

**Decision (Daniel, 2026-12-09): a community sides with its host.** `always supporter` was
rejected because the struggle region covers all of Iran; a community in Isfahan or Nishapur lives
under a Tahirid, Saffarid or Samanid lord, not the Caliph.

- Side source: the host (`domicile.domicile_location.county.holder.top_liege`), or, if the host
  has no side trait, the county's own holder.
- Source is a supporter → the Kehillah leader is a supporter (Sura, Pumbedita and the Exilarch
  under the Caliph). Source is a detractor → detractor. Neither has a side → no trait.
- Players follow the same rule; there is no free choice for now. (Vanilla's own switch, the
  Friday-prayer decision, is Muslim-only anyway.)

**Build.** `kehillah_persian_struggle_side_sync_effect`
(`common/scripted_effects/kehillah_persian_struggle_effects.txt`), run at game start for every
Kehillah participant and every quarter for every Kehillah leader while the struggle exists
(`common/on_action/kehillah_persian_struggle_on_actions.txt`). Vanilla can still change a side
through persuasion interactions and the AI switching loop (`fp3_struggle.0001`); rather than
override those vanilla files, the quarterly re-sync puts the side back. The change is silent: no
message, no catalyst.

**Debug.** `event kehillah_persian_struggle_debug.1` re-syncs every Kehillah participant and logs
`KEHILLAH persian side: matches host PASS/FAIL` with scopes.

**Live check (for Daniel), 867 start:**

1. As the Gaon of Sura: his character shows the supporter trait from day one (the Caliph is a
   supporter), and the intro shows the Kehillah paragraph.
2. Console `event kehillah_persian_struggle_debug.1`: every line in `debug.log` is PASS.
3. Play a year: no new `error.log` lines tagged with these files.
