**Status:** PROPOSED REBUILD WITH EXECUTABLE BALANCE MODEL, 2026-11-29. Daniel asked for a first pass after agreeing on employment-led growth, differentiated jobs, visible professional experience and a simpler Affluence system. This is a reviewable design/calculator, not a CK3 implementation or runtime pass. The existing resident/household economy remains active. Continues PR #87.

**Intended supersession on implementation:** the economic wealth/assessment/registered-household eligibility model in [household wealth](2026-11-27-household-wealth-and-affluence.md), [resident work](2026-11-29-resident-work-and-household-wealth.md), the separate post/office employment limits and progression in [posts](2026-11-29-household-posts-and-experience.md) and [offices](2026-11-29-communal-offices.md). Keeps native character families, political/succession rules, existing role IDs, district mirrors, charter context and pillar soft ceilings. Those systems must not be removed accidentally during economic cleanup.

# The playable loop

Infrastructure opens jobs and creates market needs. Residents fill those jobs, earn livelihoods and develop personal expertise. Commercial employment produces the surplus that sustains scholarly, charitable, diplomatic and defensive work. Growing the population without enough functioning jobs creates costs and prolonged hardship; growth therefore asks for more infrastructure or better productivity.

A player chooses the community's balance through buildings and annexes, then chooses who does the work. The same employee cannot fill several positions to bypass the population/job relationship. No special Ba'al habayit status is needed to participate in employment or Affluence. Families/status remain social and political mechanics, outside this economic UI.

# One employment system

- One main job per person, one principal worker per unlocked position. Includes the existing five single-building roles and the forty-six communal offices as well as fourteen current posts. Council duties and elected status remain separate; they do not create extra workers or extra income.
- Eligibility: adult resident courtier aged16+, Jewish, alive, capable and free; native court membership distinguishes residents from guests. Children do not enter the employment denominator or add Affluence. Adults unable to work are dependents, not failed workers. Their care needs remain real. Travel alone should not erase a resident's career.
- A two-year personal commitment may remain for voluntary reassignment; relatives are unaffected. Forced building loss/departure/death clears it. No change to political eligibility is implied.
- Vacancy removes the job's operational output, not the physical building, its slots or its entire institutional baseline. Job benefits and physical capacity must have separate ownership in the data. Higher tiers can open distinct jobs or improve a productive premises, as the current lineup does.
- Every job supplies a livelihood, with one consistent wage rule. Proposed starting wage0.04 gold/month per employee, paid by the community. Remove the old household livelihood/assessment gold loop and the separate independent-resident stipend together; otherwise the rebuild would double-pay or fabricate income. Native job-generated gold must also be owned exactly once.
- Hiring must preview wage and expected output. Institutional jobs can cost more than their direct earnings: they earn their place through their main benefits. Gross operating output, wages and available communal surplus are separately visible.

# The roster and capacity budget

The source catalogs contain65 building-linked positions (14+46+5), not forty simultaneous universal vacancies. A static maximum-tier slots/unlocks audit suggests an upper bound near53 under generous regional/access assumptions: Synagogue10, Beit Midrash8, Kahal6, Hekdesh7, walls5, plus three of Market6/Craft Row5/Bankers6/Funduq5. This is not a native construction pass and does not prove a legal campaign layout. About40 staffed roles is a plausible developed-community target, not a hardcoded limit. Final capacity requires a real blueprint/permission audit; do not add decorative jobs just to reach a count.

Move the Sofer's Room/Scriptorium branch under the Beit Midrash. Sofer handles religious/documentary writing; Master Copyist handles larger-scale manuscript production. Consolidate the duplicate Copyists route so both do not spend space unlocking the same person. Rebudget the Beit Midrash's internal slots before the move; moving two jobs there should not silently delete another scholarly specialty. Existing annexes cannot be deleted from saves as an incidental reparent.

Three other legacy court-position definitions (Treasurer, Shtadlan and adventurer Dayyan) are outside the65-building catalog. Their applicable-government/bridge behavior must be audited before a universal employment blocker is enabled, and mapped to an equivalent occupation where active. Never count a duplicate council bridge as a second worker.

# Personal experience, aptitude and one modifier

Experience is person/job-specific,0–100, retained off-duty. No lifestyle or Merchant trait is required. Related work can seed25% of the best related experience, capped20, once on first entry into a new job. This helps a practiced clerk change careers without immediately becoming a master in every related occupation. Repeat reassignment cannot reseed/grind experience.

Visible stages: Novice0–31, Experienced32–79, Master80–100. Display one active employment modifier, for example Novice Vintner → Experienced Vintner → Master Vintner. Occupations with existing titles such as Master Dyer need a separate worker-label field to avoid “Master Master Dyer.” The modifier is informational; aptitude determines actual effects. Unemployed people retain their stored experience, shown in the worker detail/appointment picker, without collecting dozens of permanent character-card icons.

Aptitude0–100 = relevant skills(up to60) + experience(up to30) + suitable/unsuitable traits(about±10). All jobs share a quarterly practice rule:2 + primary skill/10(up to2), +1 Diligent, +1 suited temperament, -1 Lazy, -1 Impatient, bounded1–6. One person-level seasonal guard prevents repeat refresh or migration farming. Individual professions can have an explicit secondary skill or qualification requirement; being able to fill a court position must not silently confer medical/rabbinic qualifications.

Effectiveness Q =0.50 +0.75×aptitude/100, ranging0.50–1.25. Experience feeds aptitude once; remove the separate current +10/+20% experience multiplier. Never apply both native aptitude scaling and another scripted Q to the same output. A novice can work usefully, a talented newcomer can compete, and long service improves an ordinary worker.

# A transparent Affluence baseline

For a first calibration, let N be able adult residents, E unique employed people, G unemployed residents still within a two-quarter arrival/adulthood grace period, U=max(N-E-G,0), and F the share of employment actually funded. No player switch to withhold wages for free labor is proposed; the calculator varies F to explore a funding failure. Funding/payroll behavior must be established with an engine probe before implementation.

Each role has its own economic weight A, a gross-income weight, its main institutional effects, a tier adjustment and relevant supply mapping. Each occupied job contributes:

`economic output = A × tier factor × Q × relevant supply satisfaction × F`

Vacancies contribute zero. Supply-independent administration/security jobs do not inherit an unrelated wine or book shortage. The prototype uses first-tier/fixed role weights, field averages and a shared shortage slider for illustration; it is not a native recipe or a claim to measure exact prices. Actual integration must use only need-fulfillment data the engine exposes, preferably coarse reliable bands rather than fabricated precision.

The proposed raw baseline is:

`150 + sum(economic output) + 120×(F×E/N) - 6×[U + E×(1-F)] + external context`

Use zero for the employment fraction when N=0; clamp raw to0–1000. The calculator sets external context0. Existing charter/war/debt terms can remain as named bounded context once tuned. Remove the old economic building points, leader-Stewardship approximation, household assets and flat market-supply term where the new job/supply terms replace them. Counting a workshop, its worker and its supplies through both old and new paths would inflate Affluence.

Apply the existing Kahal House soft ceiling afterwards (no House400, tierI700, tierII950, tierIII open;25% overflow). It affects standing, never caps earnings or construction output. Existing fading deeds/loss cushions remain. Failed native supply/funding queries must be recorded as unavailable during development, not silently treated as proof of a perfect economy.

Some workers contribute much more Affluence than others. Funded employment also provides modest security, so a Sofer or watchman counts as a supported resident while earning their main Greatness/security benefits. An unemployed courtier is not a free source of wealth. Dependents are excluded from U; their actual relief/upkeep needs remain.

# Income, support and tzedakah

Starting balance assumptions: wage0.04/month per job; communal upkeep0.01/month per adult resident; relief need0.02/month per unsupported resident, including grace arrivals and needy adult dependents. These are proposal values, not new live money flows. Native market needs still account for resource demand; adult upkeep represents communal support overhead, not a second purchase of every district input.

`pre-aid surplus = gross job revenue - paid wages - upkeep`

`giving expectation = max(actual relief need, 10% of positive pre-aid surplus)`

`retained balance = pre-aid surplus - giving expectation`

Care service can reduce the resource cost of meeting needs by at most50%; general Stability cannot substitute for food relief. A deficit means drawing reserves or leaving needs unmet, not generating negative “giving income.” The calculator shows the expected balance, not an engine treasury transaction or a simulation of reserve exhaustion.

The displayed Affluence band never sets a stepwise charity bill. Lowering the score/ceiling alone cannot reduce need. Increasing surplus always increases retained income: the extra giving share takes at most10% of an additional unit. Unemployment increases need. Deliberately destroying productivity should make life harder rather than offer an efficient escape from tzedakah. Actual high-band crisis/host demands must be audited separately; a charity formula alone cannot prove every event incentive is balanced.

# Three example communities

The executable model compares twenty employed adults at aptitude60, full funding/supply, Kahal tierI. Counts below are illustrative equal-workforce mixes, not legal native building layouts. The limits of regional annexes and three-of-four specializations are deliberately not hidden by the calculator.

| Emphasis | Staff mix | Affluence | Retained gold/month | Other strength |
|---|---|---:|---:|---|
| Commercial |8 commerce,6 crafts,2 scholars,1 care,2 administrators,1 diplomat|657 Healthy|1.69|Commercial surplus|
| Scholarly |3 commerce,2 crafts,10 scholars,2 care,2 administrators,1 diplomat|490 Healthy|0.33|Greatness164 vs commercial37|
| Fortified |4 commerce,3 crafts,3 scholars,2 care,2 administrators,2 diplomats,4 guards|510 Healthy|0.54|Protection51 vs commercial0|

These initial numbers let a scholarly or protected community support itself without matching a merchant community's surplus. They do not establish that Greatness, diplomacy or protection are worth their opportunity cost in CK3. Their actual events, loss prevention, training and access benefits need implementation and playtesting.

# Community UI

Replace the economic Households/Posts/Offices split with a Community Employment view. A compact header shows employed/eligible adults, vacancies, long-term unemployed, gross income, wages/relief and retained balance. Jobs can be grouped by premises or primary purpose; the same native Appoint/Replace/Dismiss controls remain. A role card explains its wage, primary output, aptitude, experience stage and resource shortage. Plan identifies the premises/annex that opens each missing job.

People shows every resident and separates employed, available, grace-period, dependent and guest states. The appointment picker shows relevant expertise. Family name can remain normal character context, with no special economic eligibility badge or independent-versus-registered wage treatment. The Affluence hover lists economic contributions, supported employment, hardship, external context and ceiling once each.

# Build and migration sequence

1. Merge the role schema and blocker first. Audit all68 local court-position definitions, preserve native IDs, account for cross-government bridges, and make it impossible to gain duplicate employment effects. Establish the legal blueprint/capacity budget and identify dependent/council eligibility effects before changing them.
2. Unify aptitude/practice/modifiers and the Employment/People UI. Preserve existing portraits/insets and experience. Do not silently revoke a real campaign's stacked appointments; build a visible conflict-resolution/migration record and test native callbacks before enabling a save migration.
3. Wire one income/payroll ledger and switch off household livelihood payouts/independent support in the same change. Establish native salary/received-salary and arrears behavior with probes. A scripted fallback must conserve treasury+recipients and never also charge native salary. Every commercial/institutional gold modifier gets an owner so it cannot pay twice.
4. Replace economic baseline drivers together, add grace/hardship and the continuous relief rule, then integrate verified supply readers with the existing district mirrors. Reparent Sofer with explicit old-save handling and annex-capacity changes.
5. Prove a new small community can reach its first jobs/building gates without a circular Affluence requirement. Test Worms, a small founded community, a scholarly site, a hostile/shortage site and a fully developed blueprint before broad balancing.

Families used by politics/population/succession are not removed by an economic cleanup. Migration must account for those dependencies explicitly. Fresh disposable campaigns come first. No current game, save, position, household or treasury is changed by this proposal/model.

# Review artifacts and checks

[Data, calculator and limitations](../testing/models/2026-11-29-employment-rebuild/README.md). Sixteen executable balance checks plus an offline interaction smoke test pass. There is no CK3 runtime pass, native legality solver, browser rendering check or claim that this proposed rebuild is already implemented. The working resident-work revision remains active until replacement code is built and tested.

# Initial per-job weights

All values below are tunable proposal weights at normal tier, before aptitude/supply/funding. A = economic contribution to Affluence; G = Greatness; S = Stability. Access/protection are additional capacity weights; gold is proposed gross monthly revenue, not profit. These illustrative values do not overwrite native effects.

| Job | Premises | Field | A | G | S | Access | Protection | Gold/month |
|---|---|---|---:|---:|---:|---:|---:|---:|
|Market Steward|Market|commerce|26|0|0|3|0|0.22|
|Master Dyer|Craft Row → Dyers’ Workshop|craft|24|0|0|0|0|0.16|
|Master Silk Weaver|Craft Row → Silk Weavers|craft|24|0|0|0|0|0.16|
|Master Goldsmith|Craft Row → Goldsmiths|craft|24|0|0|0|0|0.16|
|Master Tanner|Craft Row → Tannery|craft|24|0|0|0|0|0.16|
|Master Glassmaker|Craft Row → Glassworks|craft|24|0|0|0|0|0.16|
|Master Clothier|Craft Row → Clothiers|craft|24|0|0|0|0|0.16|
|Master Apothecary|Craft Row → Apothecary|craft|24|0|0|0|0|0.16|
|Vintner|Market → Kosher Winery|craft|24|0|0|0|0|0.16|
|Master Copyist|Synagogue → Sofer’s Room II, or Beit Midrash → Copyists|scholarship|16|12|0|0|0|0.1|
|Communal Banker|Bankers’ Row|commerce|32|0|0|3|0|0.3|
|Factor|Funduq|commerce|30|0|0|3|0|0.25|
|Study-house Tutor|Beit Midrash|scholarship|6|16|0|0|0|0.02|
|Hekdesh Provisioner|Hekdesh|care|3|0|14|0|0|0|
|Shammash|Prayer House|administration|10|0|10|0|0|0.06|
|Chazzan|Prayer Hall|scholarship|6|16|0|0|0|0.02|
|Gabbai of the Synagogue|Communal Synagogue|administration|10|0|10|0|0|0.06|
|Darshan|Great Synagogue|scholarship|6|16|0|0|0|0.02|
|Paytan|Sha'ar HaShamayim|scholarship|6|16|0|0|0|0.02|
|Maggid|Beit Midrash|scholarship|6|16|0|0|0|0.02|
|Resh Kallah|Academy|scholarship|6|16|0|0|0|0.02|
|Resh Sidra|Metivta|scholarship|6|16|0|0|0|0.02|
|Ne'eman|Kahal Room|administration|10|0|10|0|0|0.06|
|Shamash of the Kahal|Kahal House|administration|10|0|10|0|0|0.06|
|Tov ha-Ir|Council Hall|administration|10|0|10|0|0|0.06|
|Hospice Keeper|Hekdesh and Hospice|care|3|0|14|0|0|0|
|Rofe|Hospital|care|3|0|20|0|0|0|
|Bodek|Butchers' Hall|craft|24|0|0|0|0|0.16|
|Inspector of Weights|Kosher Market|administration|16|0|10|0|0|0.06|
|Sarsur|Market Hall|commerce|26|0|0|3|0|0.22|
|Warden of the Crafts|Guild Hall|administration|10|0|10|0|0|0.06|
|Assayer|Bankers' Row|commerce|26|0|0|3|0|0.22|
|Bill Broker|The Exchange|commerce|26|0|0|3|0|0.22|
|Keeper of the Funduq|Funduq|commerce|26|0|0|3|0|0.22|
|Dragoman|Trading House|diplomacy|8|5|5|12|0|0.04|
|Gatekeeper|Gates and Night Watch|defense|2|0|12|0|12|0|
|Captain of the Watch|Quarter Wall|defense|2|0|12|0|20|0|
|Warden of the Walls|Fortified Quarter|defense|2|0|12|0|12|0|
|Chirographer|Bond Chest|administration|10|0|10|0|0|0.06|
|Pledge Keeper|Pledge Store|commerce|26|0|0|3|0|0.22|
|Court Agent|Court Jew's Office|diplomacy|8|5|5|20|0|0.04|
|Gabbai of the Kuppah|Kuppah|care|3|0|14|0|0|0|
|Gabbai of the Tamchui|Tamchui|care|3|0|14|0|0|0|
|Hostel Keeper|Hostel|care|3|0|14|0|0|0|
|Gabbai of the Chevra Kadisha|Burial Society|care|3|0|14|0|0|0|
|Sergeant of the Watch|Watch House|defense|2|0|12|0|12|0|
|Keeper of the Strong Room|Strong Room|defense|2|0|12|0|12|0|
|Tower Warden|Refuge Tower|defense|2|0|12|0|12|0|
|Master Baker|Matzah Bakery|craft|24|0|0|0|0|0.16|
|Communal Scribe|Pinkas|administration|10|0|10|0|0|0.06|
|Tax Assessor|Tax Assessors|administration|16|0|10|0|0|0.06|
|Keeper of Privileges|Archive of Privileges|administration|10|0|10|0|0|0.06|
|Shamash of the Bet Din|Bet Din Chamber|administration|10|0|10|0|0|0.06|
|Genizah Keeper|Genizah|scholarship|6|16|0|0|0|0.02|
|Shaliach|Diaspora Network|diplomacy|8|5|5|12|0|0.04|
|Fair Agent|Fair Stalls|commerce|26|0|0|3|0|0.22|
|Keeper of Books|Book Room|scholarship|6|16|0|0|0|0.02|
|Head of the Kollel|Kollel|scholarship|6|16|0|0|0|0.02|
|Proctor of Students|Students' Hall|scholarship|6|16|0|0|0|0.02|
|Responsa Clerk|Responsa Office|scholarship|6|16|0|0|0|0.02|
|Rosh Yeshiva|Yeshiva III|scholarship|4|28|0|0|0|0.02|
|Sofer|Sofer’s Room under Beit Midrash (proposed move)|scholarship|8|20|0|0|0|0.03|
|Shochet|Kosher Market / Slaughterhouse|craft|24|0|0|0|0|0.16|
|Gabbai Tzedakah|Hekdesh|care|3|0|14|0|0|0|
|Mikvah Attendant|Mikvah|care|3|0|14|0|0|0|
