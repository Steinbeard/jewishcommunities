# Host arrest of Kehillah courtiers

**Status:** Implemented in script, 2026-12-07. In-game verification pending.

V32's existing jurisdiction allows the county holder and any de facto liege above that holder to use CK3's Imprison interaction against a Kehillah leader or courtier when the ruler has a valid imprisonment reason. For example, a known apostate can qualify if the ruler's rite treats that apostasy as criminal. The usual Imprison interaction checks still apply.

The AI quarterly check tries the leader first. If the host cannot arrest the leader and follows a non-Jewish religion, it considers adult Jewish courtiers who are free, present at court and eligible for the native interaction. The host chooses at most one eligible target per community per quarter. The usual 15% base chance and personality adjustments use the host's traits. CK3 handles the answer to the arrest. A courtier who refuses can flee through the vanilla interaction's courtier branch. The existing redemption mechanic can respond to an eligible Jewish captive.

This extends the AI targeting described in section 3 of [V32](../spec/v32-host-arrest-and-exile.md).

## Live check

The script checks passed and xTiger reported no new diagnostics on the changed scripts. The isolated live check remains pending because the session could not inspect CK3 process ownership.

In a disposable 1066 Worms campaign under a non-Jewish AI host, run `event kehillah_arrest_debug.5` from the Kehillah leader. The probe gives an eligible courtier a test crime and calls the normal quarterly selection code with a 100% roll. Advance 15 days and check `debug.log` for successful jurisdiction and for the courtier ending up imprisoned by the host or leaving the court. Use the original V32 probe on a fresh load to verify leader targeting and refusal.

## The community's leader hears how it ended (2026-12-29, Daniel)

**Status:** built, not played.

Vanilla already gives a courtier the chance to get away: 50, plus the ruler's Intrigue, minus twice the courtier's own, plus half their opinion of the ruler, minus half their boldness, and the ruler's dread, is the percentage chance that they submit. One who refuses flees the court. Only the ruler was told. A player who leads the community now gets a message, "Arrested" or "Escaped Arrest" (`kehillah_arrest.0020`), for any courtier and any crime. The odds are unchanged.
