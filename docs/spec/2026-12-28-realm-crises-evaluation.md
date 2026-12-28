**Status:** evaluation for Daniel, 2026-12-28, nothing built. By reading script and docs only; no game was run. Answers his notes on realm-wide crises (`docs/spec/2026-12-28-realm-wide-crises.md`). Engine side: crises that strike several communities (`docs/spec/2026-11-01-multi-community-crises.md`), an earlier unbuilt spec that already works out most of it. History is from general knowledge and was not checked against sources. "**(J)**" marks a judgment call.

# Realm-wide crises: which kinds, which dangers, what first

## Three corrections to the proposal

1. **Expulsion is already realm-wide.** A ban is a realm law. It gives every community an edict, and since 27 December the ruler hears all of them together, with one speaker and the gold added up (`kehillah_expulsion.0002`). The per-town form is the exception: `kehillah_crisis_targeted_expulsion_effect`.
2. **No vassal acts today.** Every decree, demand and edict comes from the top lord (`domicile_location.county.holder.top_liege`). "A vassal's act falls on his own lands, as now" is not how it works.
3. **Speyer 1084 was a welcome, not a crisis:** the bishop gave the Jews a walled quarter and a charter. It is a precedent for a town's own lord *favouring* them.

## A. Inventory

"Roll" is the quarterly incident roll: Danger / 10 percent, at least 0.25, at most 12. "Lord" is the top lord. Weights are before modifiers.

| Kind | Trigger | Who causes it | What it does | How it ends |
|---|---|---|---|---|
| Badge / ghiyar | Roll, weight 10 (+10 hard teaching, +10 Muslim or after 1215). Christian lords from 1110 | Lord, pressed by a cleric, preacher, council, merchants or his own zeal | A race: enforced, laid aside, withdrawn. Enforced: Danger +10, dress, perhaps fines | 10, 15 or 20 years, or repeal |
| Servants' decree | Roll, 15 (+10 hard teaching, -10 after 1215). Christian lords | Same | Same race. Lower Affluence, Danger +3 | Same |
| Trial of the Talmud | Roll, 10 (+10, +10 after 1230). From 1110, needs a Talmud | A named accuser | Seizure, hearing, books burned or acquitted | Verdict |
| Disputation; friars in the synagogue | Roll, 20 each (+15). From 1110 | A friar or monk | A duel of learning; Stability, the lord's outlook, censorship | One or two events |
| Accusation (blood libel, blasphemy) | Roll, 30; half before 1144. Rest 20 years | Townspeople, a named witness | Opens the community crisis | Defused, riot or mob |
| Holy Week | Roll, 40 in March and April. **Also** a second roll for players (4%) | The town | A blow or stones; or a full crisis | One event, or the crisis |
| The bonds | Roll, 10 (+15 hard times), needs a debtor. **Also** a second roll for players (0.5 to 2%) | A debtor lord | Bonds burned, or a riot; or a full crisis | Same |
| A mob by itself | Roll, 5 (+10 hard times). Rest 15 years | A local agitator | Agitation, armed host, attack | Spared, held, bought off, struck |
| A child stolen to the font | Roll, 3 (+4 at Danger 60). Rest 20 years | A neighbour | A chain about one child | Recovered or lost |
| Only talk | Roll, 20 | - | Nothing | - |
| Popular crusade | A Catholic crusade; first time certain, then 50%; 15 years apart | A preacher | One host, town after town | Spent, beaten or gone east |
| Popular rising | A peasant war against the county's holder | The rebel leader | One blow to Stability and Affluence | At once |
| The Lord's Demands (levy) | 4% a quarter if cold, 10% if hostile. Rest 5 years | Lord | Pay two or three medium sums, or lose a charter term | One event |
| Tribute term (tallage, jizya) | The charter: waived, customary, heavy | Lord | A standing share, not a crisis | Next charter |
| Settlement law lowered | Yearly review, 15% for each community; a struck quarter; a decree under a hostile lord (20%) | Lord | Worse charters, Danger +8 or +15 | Raised again |
| Expulsion from the realm | The law reaches Banned | Lord | Edict, common hearing, a year of grace, seizure, community ends | Repeal, leaving, hiding |
| Expulsion of one town | After a crisis, a cold lord who had given no protection; or he expels a Messiah's followers | Lord | Same edict, one community | Same |
| Arrest of a leader or member | A crime, or the lord's roll | Lord | Prison, or flight | Release or exile |
| Granada, December 1066 | Historical chain | Local rivals | A crisis with its own opening | Chain end |
| A movement's Messiah | Feverish region | The man, then the lord | Danger, an edict, or shelter | Movement ends |

**How often.**

| Record | Result |
|---|---|
| Soak of 32 years, 21 communities, first tuning (V41) | 72 rolls: 24 mobs, 21 accusations, 12 badges, 7 disputations, 6 friars, 1 trial, 1 Holy Week. 37 pogroms |
| Soak of 30 years, after retuning | 57 rolls, 17 only talk; 5 mobs, 12 accusations; 9 pogroms |
| Worms, 20 years (16 October) | 1 accusation, 1 disputation. No badge, trial, mob or expulsion |
| Long game, 18 years, 77 communities | About 10 crises, 4 pogroms: **one crisis for each community in about 140 years, one pogrom in about 350** |
| Policy review (12 October) | The law moved 3 times in about 58 years, before its chance was raised from 10 to 15 |

No record counts decrees, levies or edicts in the present build. The next long game should.

## B. Case by case

| Kind | Decision | History | What happens to the content |
|---|---|---|---|
| Badge / ghiyar | **Realm only** (J) | Lateran 1215, England 1218, al-Hakim, the Almohads: a sovereign's law | The present situation becomes the realm version. A realm with one community is the same crisis with one member. Drop it from the town roll |
| Servants' decree | **Realm only** (J) | Gregory VII to Alfonso VI, 1081; Lateran 1179 | Same. It is the only dress-and-custom law a Christian realm has before the badge |
| Trial of the Talmud | **Both, realm later** | Paris 1240 to 1242 took the books of all royal France | Town trial stays. After 1230 a king's trial for the realm, with one disputant |
| Disputation, friars | **Town only** | A friar comes to one synagogue; even Barcelona 1263 put one man on trial, not a realm | Unchanged |
| Accusation | **Town only** | Norwich 1144, Blois 1171, Fulda 1235 | Unchanged. It becomes the main cause for singling out a town |
| Holy Week | **Town only; merge** | Yearly local custom | Keep the incident; when it goes badly it opens the crisis. Cut the players' second roll (J) |
| The bonds | **Town only; merge** | York 1190: debtors burned the bonds | Same merge with the "debts" opening (J). Cancelling debts across a realm (France, 1180s) belongs to the levy or expulsion |
| Mob, crusade, rising | **Not a realm act** | 1096, 1146, 1298: a host moves on and each town has its own fate | Unchanged. A wave is linked town crises, as the November spec says |
| Child stolen | **Town only** | A story of one family | Unchanged |
| The Lord's Demands | **Both** | Realm: the English tallage of 1210. Town: a lord squeezing one rich community | New realm levy. The town demand remains for a realm with one community, or a leader the lord dislikes |
| Tribute term | **A standing term** | Jizya and yearly dues | Not a crisis. A lost realm levy may raise it to heavy for all |
| Settlement law | **Realm only** | - | Unchanged. It is the road to expulsion |
| Expulsion from the realm | **Realm, as now** | England 1290, France 1306, Spain 1492 | Unchanged, plus a stay (section D) and a map pin later |
| Expulsion of one town | **Keep, only with a story** | Mainz 1012, Bury St Edmunds 1190, Leicester 1231 | Widen its causes, below |
| Arrest | **Town only** | One man | Unchanged. The arrests of 1278 in England would make a good realm crisis much later |
| Granada, the Messiah | **As they are** | - | Unchanged |

**Dead code to cut in passing:** events `kehillah_incident.0001`, `.0010`, `.0040` and `kehillah_accusation_check_effect` have no live caller. Some of their texts are still used by the decree events, so move those first.

### Singling out one town

Use one pattern: **the town's own lord asks, and the sovereign grants it.** At Bury St Edmunds in 1190 the abbot had the king's leave. This fits a hostile count under a tolerant king and needs no new kind of edict: the sovereign still issues it, and the present targeted edict carries it. Letting a vassal expel by himself would touch the hearing, the seizure, the lapse check and the heir's rules.

An edict on one town needs at least one of these. All can be read from state the mod has.

| Story | What to read | Fit |
|---|---|---|
| A crisis ended badly | The present ruler's judgment | Built |
| He sheltered or followed a Messiah | `kms_support` | Built |
| An accusation in the last ten years, not disproved | `kehillah_accusation_cooldown`, plus one new mark for how it ended | Strong; Blois, Fulda |
| The town's lord owes the community | `kehillah_community_debtors`, `kehillah_owes_community_trigger` | Strong. He also gains the debt |
| The town's lord is hostile, the king is not | `kehillah_outlook_band_value` of the county's holder | Strong with a second cause; weak alone |
| Rivals in trade | Sales to the town, a tax-collecting grievance | Fair. No guild exists as a character, so name the lord's steward |
| A quarrel over a convert | A lost disputation, a child recovered | Fair; needs a mark that lasts |
| A Bet Din ruling | - | Weak. No ruling is recorded as offending the town. Leave out |

Two causes, or one and a hostile town lord, should be needed (J).

## C. Danger by kind

**Recommendation: (ii), a small set of factors, with the total still one number.** Four pressures and the lord.

| Option | For | Against |
|---|---|---|
| (i) One number with weights | Cheapest | The player cannot see why he got a trial and not a mob |
| **(ii) Four pressures and the lord** | The Community Safety tab already groups Danger in eight cards, so most of it exists. The total, the bands and *People are afraid* stay as they are | Some terms move between cards |
| (iii) Separate tracks | Clearest causes | Five rolls to balance, the pillar rebalance must be redone, more to read |

### The mapping

| Factor | Inputs, all existing unless marked | Raises | The player's answer |
|---|---|---|---|
| **The street** (resentment) | Recent incidents, local agitation, plague and war (while they last and after), an army in the town, the badge, the servants' decree, the preacher's grievance | Accusation, Holy Week, mob, child stolen | Cultivate Goodwill (Shtadlan), the watch, walls, winning the accusation |
| **The church** | The host's teaching, a crusade and what it left, a Messiah sheltered or preached against, *new:* a hostile head of faith (+5) | Trial, disputation, friars; realm: dress and servants | The cleric's assurance (a chance under Cultivate Goodwill), appeal to the head of faith, a won disputation |
| **Jewish power** | Greatness, the realm's seat, a vizier's post, court rivals, envy of favour at court, a dispute taken to the lord | Servants' and office decree, arrest, the town edict | Gift to the lord, settling disputes at home, giving up the post |
| **Debts and trade** | Affluence, lords in our debt, collecting taxes, the collector's and distraint grievances, sales to the town | The bonds, the levy; realm: levy, expulsion | Forgive a Debt, stop collecting, no sales to the town |
| **The lord** (signed) | His outlook, his opinion of the leader, the settlement law, defiance; less the charter, the Shtadlan, royal protection, goodwill | Not a kind of its own. He decides whether the mob succeeds, and doubles or halves realm acts | Petition the Host, gifts, Seek Protection, a charter term |
| **Shields** | Stability, walls, watch, the lull | Lower the total | As now |

**Gaps in the counter-moves:**
- **Nothing hides wealth.** A communal rule against display (a *takkanah*) would be the natural answer to Affluence, the largest single term. Later; it needs its own small design.
- **Charity to townsfolk** exists only as a chance good turn with the neighbours under Cultivate Goodwill.
- **A weak ruler** (a child, a contested throne) is not read at all. The rebalance already counts a new lord against Stability, so adding him here would count him twice. Leave it out for now.

### How it works

- **The town roll keeps its chance.** Only the choice of kind changes: each kind's weight gains the points of its factor. Example: the accusation is 30 plus the street, the bonds 10 plus debts.
- **A realm act does not use the town total.** Walls, a watch and Stability do not stop a king, and the median total is 0 anyway: the floor hides about -26. It reads the average, over the realm's communities, of the factor that belongs to it, then the lord.
- **Starting numbers, not simulated (J):** for a ruler with two or more communities, each year 1% plus a tenth of the average church factor; doubled if hostile, half as much again if cold, halved if well-disposed; at most 4%. Ten years' rest. An ordinary Christian king with a strict teaching gets 2%, a hostile one 4%.
- **Expulsion needs no new roll.** The yearly policy review is that roll, and it already names debts, zeal, clergy and grievance.

### Against the pillar rebalance

- **The split moves nothing** if every term keeps its size. Only the head of faith adds (+5). So it can land before or after the rebalance.
- **A decree hits twice.** Enforced, the badge is -30 Stability, and its +10 Danger is another -20 through *People are afraid* once Danger is over 20. Lower Stability then raises Danger by about a tenth more. Total about **-56**; a ban about **-78**. A realm decree does this to every member, so it adds no further drag of its own.
- **The rebalance should raise Danger by 15 to 25 points** in most communities. Measure that in a long game before raising any crisis chance. Its own advice, to weaken Stability's shield first, still holds.

**A fault found:** six terms of the total are on no card of the Community Safety tab: the four kinds of lasting resentment, the dispute and the Messiah. The cards therefore do not add up to the score. The remapping fixes this.

**Cost:** small to medium. One values file regrouped, seven cards instead of eight, the weights in the incident roll, about fifteen texts.

## D. Buying a stay

**Yes, it is simple.** No new situation, no change to the common hearing.

1. **When:** only after the common plea was refused, so that acting together comes first. Never against an edict on one town.
2. **How:** a third standing decision, *Buy Leave to Stay*, beside *Answer the Edict* and *Leave in Good Order*. Price: one and a half times the ransom, from the chest, to the ruler.
3. **Who agrees:** a computer ruler, unless he is hostile and not greedy. A player ruler gets a short letter: take the silver, or refuse.
4. **What it does:** marks the community title with the ruler's name for ten years and clears its edict. Clearing exists.
5. **How it ends:** by itself. The mark names the ruler, so when he dies or the years run out the quarterly pass finds a banned community without leave and starts a new edict. A new ban by the same ruler also voids it.
6. **What it does not do:** the ban still stands, with its Danger (+15), its Stability drag (-40) and its poor charter. That is the price of staying.

| Touches | Work |
|---|---|
| `kehillah_expulsion_triggers.txt` | One trigger: has leave from the present lord |
| `kehillah_expulsion_effects.txt` | A buy effect; the check at both places where the quarterly pass starts an edict; void it on a new ban |
| `kehillah_expulsion_decisions.txt`, `_values.txt`, `_events.txt` | The decision with the computer's weights, the price, the player ruler's letter |
| Localization | About eight lines |

**Risk:** if every rich computer community buys a stay, expulsion means little. Limit it to **two communities in a realm** (J). **Cost:** small; the smallest item in this note.

## E. The smallest first version, revised

**What changes from the proposal:** all three present decrees go realm-wide, not dress law alone. Before 1215 a Christian realm has no badge, so a player who starts in 1066 would otherwise never see the feature. The stay is included because it is cheap and stands alone.

| # | Build | Files |
|---|---|---|
| 1 | **A spike first.** One decree with three communities under one ruler, from the console: members by list, one dropped, the verdict on all, save and reload. **Stop if a list does not work in `is_character_valid`** | `kehillah_decree_debug_events.txt`, `kehillah_decree_situation.txt` |
| 2 | **The member list.** The situation keeps a list of titles in place of one. Each title still points to the situation, so most of the 36 lines that read it from the title stay; the 9 that read the single title change | `kehillah_decree_situation.txt`, `_effects.txt`, `_triggers.txt` |
| 3 | **Start, verdict and end for all.** Start at once, not when a player closes his window. A community in another crisis is bound but takes no part. End from a delayed event | `kehillah_decree_effects.txt`, `kehillah_decree_events.txt` |
| 4 | **One envoy.** The best Shtadlan speaks for the realm, chosen as at the edict's hearing | `kehillah_decree_events.txt`, `_values.txt` |
| 5 | **The common purse.** One share for each member; computer leaders pay or not by their chest. What the silver does grows with the shares paid | Same, `kehillah_decree_situation.txt` |
| 6 | **Realms without a player** resolve in one hidden roll with no situation | `kehillah_decree_effects.txt` |
| 7 | **The yearly realm roll** for computer rulers, once for each ruler, as the policy review does. Take the decrees out of the town roll and give their weight to "only talk" | New `kehillah_realm_act_effects.txt`, `_values.txt`; `kehillah_incident_effects.txt`, `kehillah_expulsion_on_actions.txt` |
| 8 | **The player ruler:** one decision to proclaim or repeal; no roll in his name. The envoy comes as an event (exists); the opening and the verdict are news | `kehillah_decree_decisions.txt`, `kehillah_decree_events.txt`, `kehillah_decree_repeal_effects.txt` |
| 9 | **Danger by factor:** cards, weights, head of faith | `kehillah_danger_values.txt`, `kehillah_safety_view_values.txt`, `kehillah_crisis_military.gui`, `kehillah_incident_effects.txt` |
| 10 | **The stay** (section D) | The expulsion files |

Items 9 and 10 do not depend on the others and can be built first.

**One difference from the proposal (J):** computer communities share the verdict; they do not each roll how they fare. One ruler gives one answer, and shared fate is the point.

**Left for later, in this order:** the town edict with its stories; the realm levy; an edict as a situation with a map pin; the king's trial of the Talmud; the rule against display; waves; councils and forced conversion.

### Engine facts and traps

- **Participants:** `is_character_valid` decides who belongs, and is checked again. Manual adding does not get round it. A list there is likely to work but is untested; hence item 1.
- **Map pins** are drawn only for `situation_group_type = natural_disasters`. One situation has one centre, so put the pin on the ruler's capital and colour the members' counties.
- **`end_situation`** inside the situation's own phase `on_start` crashes the game. The decree already ends through `kehillah_decree.0099`; keep that, and clear every member's marks there.
- **Count a realm act once.** Today each decree adds 1 to the faith's recent incidents, which is 3 Danger for *every* community of that faith. Eight members would add 24. Each edict likewise stirs the region's messianic hopes by 20 for each community. Both must run once for each act.
- **Only talk:** under a Muslim lord few kinds remain once the ghiyar leaves the town roll. An earlier soak showed the rest then falls to mobs; item 7 prevents it.
- **The year of quiet** after a crisis should go only to members who played it. Otherwise a decree protects a whole realm from accusations for a year.
- **Script values reload slowly:** any save in that folder freezes a debug game about half a minute.

## Open choices for Daniel

1. **Are the badge and the servants' decree realm laws only, with no town version, and the Christian badge only from 1215 (now 1110)?** Recommended: yes. A realm with one community plays the same crisis alone.
2. **Is a single town expelled only when its own lord asks and the king grants it, with a recorded story behind it?** Recommended: yes, and two causes, or one and a hostile town lord.
3. **Four pressures and the lord in place of the present cards, with one total?** Recommended: yes. Plague and war move into "the street".
4. **A stay: only after the common plea fails, for ten years or the ruler's life, and at most two in a realm?** Recommended: yes to all.
5. **One verdict for the whole realm, or does each computer community roll how it fares?** Recommended: one verdict.
