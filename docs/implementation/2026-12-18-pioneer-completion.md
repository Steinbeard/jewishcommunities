**Status:** Source implemented 2026-12-18; runtime and presentation pending.

# Pioneer study completion and schools

Supersedes the delayed Beyond Your Teachers event in [mastery depth and lineages](../spec/2026-12-12-mastery-depth-and-lineages.md) and extends the [study breakthroughs](2026-12-17-study-breakthroughs.md) result.

- A first all-time rite frontier at depth 3 or higher still uses the existing record gate. The initial completion event acknowledges the interpretation and awards the supported Great Work commentary Spark automatically if that discipline has no held Spark. The reward box and choice hover describe the award. A held Spark is preserved by ordinary responses; the explicit replacement option accepts the new idea and opens the same follow-up planning (or closes if no scheme). It does not start writing. The old event is retained only for already queued saves and debug use; no new delayed event is scheduled.
- A pioneer course skips the ordinary random reread inspiration roll. Its new-spark toast is suppressed in favor of the result. An AI scholar still automatically takes the idea. The silent yeshiva route does not overwrite a player-held Spark.
- The new Spark keeps the particular pioneering reading in its own discipline slot. Selecting the writing project snapshots the reading before the Spark is consumed, so another independent Spark cannot change that project. Existing save pointers still work through the old fallback.
- Teaching: a Rosh Yeshiva (appointed or eligible self-heading community leader) who pioneered a work/reading may found a school by teaching three distinct students to at least the pioneered tier, with the teacher's recorded mastery at least the tier attained. Credit is per work and reading and requires the existing actual-teacher relation. Repeat steps by the same student do not count. The school's living qualifying students join its lineage unless they already lead their own school. A single learning notification announces the founding. The threshold of three is an initial tunable design choice. Authorship-based school founding remains unchanged.
- Debug: after the completion event appears, run `event kehillah_study_flow_debug.4` to inspect the pioneer flags, spark status, and teacher school count for Torah Peshat. The probe is read-only. To verify the UI, test a pioneering course with an empty discipline, then with an existing spark; confirm the same completion event shows the award or replacement option and no later Beyond Your Teachers. For teaching, use distinct students reaching the same pioneered advanced tier and verify the third qualifying student founds the school, not repeat steps or an unqualified teacher.

## Verification and publication

- Four pioneer completion, five depth frontier, and eleven study flow source checks passed. The Terra live tester was blocked by denied CIM process ownership access; no game was launched or controlled.
- The shared master checkout contains substantial other work. Git metadata is read-only under the active sandbox, so this local change cannot safely be committed, pushed, or opened as an isolated PR from this session.
