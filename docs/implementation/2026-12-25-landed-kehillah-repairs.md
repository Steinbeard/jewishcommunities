**Status:** BUILT and played 2026-12-25 (Worms, 1066, CK3 1.21.2). Stage 0 of
[From community to kingdom](../spec/2026-12-25-from-community-to-kingdom.md). What it does is in
[the repair spec](../spec/2026-12-25-landed-kehillah-repairs.md); this note says where the code is, what was seen in the game, what
wasn't, and what the engine does that nobody would guess.

# Repairs to the landed Kehillah, the rising and the High Priesthood: as built

## Where it is

| What | Where |
|---|---|
| End of the charter, no new one for a leader with land or a lord | `kehillah_maintain_host_charter_effect`, `kehillah_end_host_charter_effect` |
| The rising: truce, the king's heir, an ally's own town | `kehillah_revolt_cb.txt`, `kehillah_revolt_effects.txt`, `kehillah_revolt_triggers.txt` |
| Soldiers, ranks, wars, the contract with a liege | `kehillah_landed_government.txt`. Its header lists what must differ from the landless government |
| Increase Control in County | `kehillah_vanilla_task_overrides.txt` |
| Which government a leader is on, and his chest | `kehillah_reconcile_landed_government_effect`, `kehillah_note_chest_effect`, `kehillah_landless_again_effect`, `kehillah_landless_leader_no_lord_effect` (all in `kehillah_sanhedrin_effects.txt`) |
| When that is asked | `kehillah_landed_on_title_gain`, `kehillah_landed_on_title_lost` (`kehillah_synod_on_actions.txt`), then `kehillah_synod.0003` the next day |
| The war for Jerusalem | `kehillah_sacred_homeland.txt`, now kept by hand; its script stops with that message |
| The promise kept | `kehillah_revival_on_actions.txt`, `kehillah_revival_events.txt` |
| The High Priesthood | `kehillah_kohen_gadol_effects.txt`, `kehillah_kohen_gadol_events.txt`, `kehillah_kohen_gadol_on_actions.txt`, `kehillah_priestly_succession_laws.txt`, `kehillah_priestly_values.txt` |
| No distance between Kohanim and sages | `temple_authority_kohanim_doctrine` in `kehillah_torah_tradition_doctrines.txt`, a full copy of the base game's with one number changed |
| Pay in gold or into the chest | `add_treasury_or_gold` in the contract, work and ruler-ask files |
| The community ends and the leader keeps his land | `kehillah_expulsion_effects.txt`, `kehillah_expulsion_events.txt`, `kehillah_dissolution_events.txt`, `kehillah_departure_finish_effect` |

**To test:** `kehillah_revolt_debug.7` reports a leader's land, government, Quarter, lord, charter and truces. It needs
`kehillah_revolt_debug_king` on him first, set to the king it should ask about. `kehillah_kohen_gadol_debug.0004` gives the player
what the High Priesthood asks for, `.0005` reports the law, the holder and his heir, and `.0006` kills the High Priest.

## What was seen

Risings were won and lost by console, not by fighting.

| Game | Seen |
|---|---|
| **The rising, for a county and for a duchy** | The winner is nobody's tributary, both sides are bound by a truce, an ally keeps his Jewish town, and the leader has levies, regiments and knights |
| **The king dies in the war** | It goes on against his heir, and the victory takes the land from the heir |
| **White peace and defeat** | No truce, no land, the letter of defeat |
| **A messianic rising** | The war for Jerusalem can be declared from the Rhine. Taking the city brings the fulfilment the next day. Without it, the reckoning comes |
| **Recover Holy Site** | A ruler with the tenet and no mission is offered only the holy site next to his land |
| **The last county** | The next day: Kehillah government, Quarter, chest, no regiments, no lord. No Game Over, also for a High Priest who heads the faith |
| **A landed leader's death** | Community, land, government and Quarter stay together, for a rising's winner and for a leader who was granted his county |
| **Pay** | 50 gold arrives as gold for a landed leader and in the chest for a landless one |
| **The priest-king** | He keeps his Quarter and government and heads the faith. When he dies without having voted, his grown son who is a Kohen has the office the next day, on the church's government, with an heir |
| **A courtier as High Priest** | A Kohen follows him. When the office lapses, the faith has no head again |
| **The Sanhedrin restored over a High Priest** | The Nasi stays head, a quarter later too. The High Priest keeps the office under him, and its law |
| **The five rites** | They stay in the faith when Ashkenaz takes up the authority of Kohanim (distances 35 to 90; the split comes at 100) |
| **The Samaritans** | A Kohen follows their High Priest, as before |
| **A charter left over from the unrepaired mod** | Gone within a quarter, without an error |
| **Ten years without a player** | Four computer leaders held land at the start. After ten years none was in debt or at war, and three still had land, Quarter and government, one of them under a new leader. The fourth, priest-king at Jerusalem, lost the city to a Fatimid neighbour in a war nobody staged: the office ended, the faith had no head again, and he led his community on its own government, with Quarter, chest and charter. No error came from any file of this work, and the log was still recording |
| **An endorsed outsider** | He takes community and county together. Before the death `current_heir` of the county named another man |
| **A county given to a courtier** | He becomes the leader's vassal, on feudal government |
| **A leader who is a vassal** | He owes taxes and levies: 0.24 gold and 39 men from Worms. The contract window opens and can be changed |
| **The Sanhedrin's Nasi as a caliph's vassal** | With Jerusalem under Egypt he heads the faith, a month later too, and has his Quarter and a contract |
| **A landless leader with a regiment** | He keeps it at the yearly check if he never held land. A leader who loses his county loses the regiments with it |
| **A Kohen son who is a count** | Under his father he is passed over, and a landless brother has the office the next day. The leader's own heir may hold a county |
| **An edict of expulsion against a leader with land** | The families go, half his wealth is seized, and he stays as a feudal lord with his county. No wanderer's title, no Game Over |
| **The community collapses** | With land he stays as a feudal lord; without it he is on the road with a camp |

## Not played

- A rising fought with armies from start to end.
- A save made on the old version. The state such a save would be in was set up by console instead. Whether a leader who is already a
  vassal in such a save gets his contract isn't known.

## What the engine does

- **Ending a tribute wipes the truces** between the two sides. Set the truce afterwards.
- **A chest becomes gold when the title change is resolved.** What was in it must be read before.
- **A computer ruler is moved to another government before `on_title_gain` runs.** A trigger on his Kehillah government is then
  already false. Ask what his first title is.
- **A vassal who loses his last county stays a vassal.**
- **A war can be allowed and still not be offered,** because every war needs diplomatic range.
  `can_declare_war` in the console answers for the ruler, not for the title.
- **A head of faith on land with priests for clergy goes on the church's government,** and his Quarter is gone. With lay clergy he
  keeps his own. That is why the priest-king's clergy are laymen.
- **A rite splits off at a distance of 100,** and the notice is sent before any script can bring it back. A doctrine may carry a
  negative distance. When the faith's head or clergy changes, several rites split off for a moment and are brought back the same day.
- **A player who is the only elector of a title never votes,** and the title falls to whoever the game finds.
- **The base game replaces the succession law** on a ruling head's title whenever a rite changes.

- **A government without a `vassal_contract_group` owes its liege nothing,** and says so nowhere but in the liege's list of subjects.
- **An effect in an event option is walked every frame to build its tooltip.** The collapse page had the whole teardown in its button
  and wrote about 9,000 error lines a second while it was open, so it now runs in the hidden `kehillah_dissolution.0003`.
- **`python -m unittest discover` in `scripts/` rewrites mod files** (the employment test builds them). Run the tests in a copy.

## Not from this work, but seen

- **Repaired on the way:** our copy of the game's list of governments lacked `merchant_government`, new in 1.21, so the base game's
  merchants lost sixteen modifiers with this mod on (`common/defines/01_kehillah_defines.txt`).
- `kehillah_commentary_use_generated_effects.txt:44` compares two things of different kinds: 24 lines in ten years.
- Studying can try to give a courtier a personal tenet, which the game refuses with one line in `error.log`
  (`kehillah_minds_effects.txt:72`).
- Vanilla's merchant trade events write many errors of their own.
