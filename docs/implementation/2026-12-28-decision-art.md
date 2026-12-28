# Decision art: four new pictures, and no more borrowed ones

**Status:** built 2026-12-28. Not seen in the game, and xTiger has not been run. Follows section 3.6 of [the audit](../iteration/2026-12-28-audit-opinions-costs-decisions.md); how the earlier pictures were made is in [the prompts of 23 December](2026-12-23-decision-art-prompts.md).

Daniel asked for the four pictures the audit names, painted with his ChatGPT. He turned down the audit's merges, so every decision stays: where 3.6 gives a picture to a merged decision, each decision it would have taken in gets that picture. Only picture lines changed. Overrides of base-game decisions keep the base game's pictures.

## Which decision shows what

43 decisions changed. Names are short for `kehillah_decision_<name>.dds`; "(both)" means `_europe` and `_mena`, chosen by `kehillah_decision_art_mena_trigger`.

| Decision | Id | Old picture | New picture |
|---|---|---|---|
| Make Our Case | `kehillah_crisis_case_decision` | base game `decision_realm` | `quarter` (both) |
| Parley with the Host | `kehillah_crisis_armed_parley_decision` | base game `decision_realm` | `quarter` (both) |
| Contribute N Gold (+1 Held) | `kehillah_crisis_contribute_decision` | base game `decision_golden_age` | `quarter` (both) |
| Seek Relief | `kehillah_crisis_recovery_relief_decision` | base game `decision_golden_age` | `morning_after` |
| Settle the Reckoning | `kehillah_crisis_recovery_reckoning_decision` | base game `decision_realm` | `morning_after` |
| Ask Another Kehillah for Books | `kehillah_crisis_recovery_books_decision` | base game `decision_realm` | `morning_after` |
| Demand Justice | `kehillah_crisis_recovery_justice_decision` | base game `decision_realm` | `morning_after` |
| Redeem the Captives | `kehillah_crisis_recovery_captives_decision` | base game `decision_realm` | `morning_after` |
| Speak for the Forced Converts | `kehillah_crisis_recovery_returnees_decision` | base game `decision_realm` | `morning_after` |
| After the Danger | `kehillah_crisis_aftermath_decision` | base game `decision_golden_age` | `morning_after` |
| Take Stock at the Gate | `kehillah_crisis_held_accounting_decision` | base game `decision_siege_warfare` | `morning_after` |
| Raise the Banner | `kehillah_raise_the_banner_decision` | base game `decision_misc` | `quarter` (both) |
| Prepare the Rising | `kehillah_prepare_the_rising_decision` | base game `decision_misc` | `quarter` (both) |
| Prepare the Defence | `kehillah_trial_defence_decision` | base game `gdp_republic_assembly` | `book_cart` |
| Seek Protection | `kehillah_trial_protect_decision` | base game `decision_knight_kneeling` | `book_cart` |
| Save the Books | `kehillah_trial_books_decision` | base game `decision_golden_age` | `book_cart` |
| After the Verdict | `kehillah_trial_aftermath_decision` | base game `gdp_republic_assembly` | `book_cart` |
| After the Decree | `kehillah_decree_aftermath_decision` | base game `decision_golden_age` | `morning_after` |
| Establish a Head of the Jews | `kehillah_establish_nagid_office_decision` | base game `decision_realm` | `charter` |
| Abolish the Head of the Jews | `kehillah_abolish_nagid_office_decision` | base game `decision_realm` | `charter` |
| Ask for a Head of the Jews | `kehillah_ask_nagid_office_decision` | base game `decision_realm` | `charter` |
| Secure Construction Permission | `kehillah_secure_construction_permission_decision` | base game `decision_spend_money` | `charter` |
| Invest in a Voyage | `kehillah_invest_in_voyage_decision` | base game `decision_spend_money` | `loaded_quay` |
| Ask Around for Work | `kehillah_ask_for_work_decision` | base game `gdp_decision_become_merchant` | `loaded_quay` |
| Do Teshuvah | `kehillah_teshuvah_decision` | base game `decision_misc` | `synagogue` (both) |
| Compose or Perform Sacred Verse | `kehillah_sacred_liturgy_decision` | base game `decision_misc` | `synagogue` (both) |
| Remember Those Who Endured | `kehillah_commemorate_faith_decision` | base game `decision_misc` | `synagogue` (both) |
| Announce a Revelation | `kehillah_announce_revelation_decision` | base game `decision_major_religion` | `synagogue` (both) |
| Proclaim the Messiah | `kehillah_messianic_mission_decision` | base game `decision_major_religion` | `jerusalem` |
| Appeal for Communal Aid | `kehillah_write_to_communities_decision` | base game `decision_misc` | `scribe` (both) |
| Appeal for Rebuilding Aid | `kehillah_crisis_recovery_appeal_decision` | base game `decision_misc` | `scribe` (both) |
| Judge a Book | `kehillah_judge_a_book_decision` | base game `decision_misc` | `bet_din_room` |
| Take Up the Community's Ways | `kehillah_take_community_culture_decision` | base game `decision_tale` | `sermon` (both) |
| Take Up the Community's Custom | `kehillah_take_community_rite_decision` | base game `decision_tale` | `sermon` (both) |
| Join the Jewish People | `kehillah_join_hebrew_people_decision` | base game `decision_realm` | `welcome` (both) |
| Join the Local Jewish People | `kehillah_join_local_jewish_people_decision` | base game `decision_realm` | `welcome` (both) |
| Step Down and Take to the Road | `kehillah_step_down_decision` | base game `ep3_decision_city` | `on_the_road` (both) |
| Leave the Yeshiva | `kehillah_leave_yeshiva_decision` | base game `decision_misc` | `yeshiva_visit` (both) |
| Restore the Exilarchate | `kehillah_restore_exilarchate_decision` | base game `decision_major_religion` | `gaon_academy` |
| Stay with My Community | `kehillah_stay_with_community_decision` | `quarter` (both) | `seek_seat` (both) |
| Answer Other Communities Again | `kehillah_open_to_call_decision` | `quarter` (both) | `seek_seat` (both) |
| The Dispute Over the Seat | `kehillah_dispute_status_decision` | `quarter` (both) | `seek_seat` (both) |
| Warn a Community | `kehillah_ms_write_letter_decision` | `quarter` (both) | `scribe` (both) |

## The new files

| File | What it is |
|---|---|
| `book_cart`, `morning_after`, `charter`, `loaded_quay` | the four new paintings, one version each |
| `welcome_europe`, `welcome_mena` | the two yeshiva door pictures, repainted by Codex from a step farther back. Join the Jewish People and Join the Local Jewish People are in a list group that shows the middle of a picture, and the original would have been cut through the eyes |
| `on_the_road_europe`, `on_the_road_mena` | the travellers and the riverboat painted on 23 December and not used until now (`yeshiva_visit_*_close`) |
| `synagogue_europe`, `synagogue_mena`, `bet_din_room` | cut from the event scenes of the same names |

- **The audit was wrong on one point:** the yeshiva door was already in the game, as `yeshiva_visit`. What lay unused was the picture of travellers. So Leave the Yeshiva uses `yeshiva_visit` as it is, and Step Down uses the travellers.
- **Sources:** the 1100x440 PNGs of the six new paintings are not in Git. They are in `D:/ck3-letsplay/work/decision-art/` on Daniel's machine, with the raw paintings in `raw/`. Copy the six into `scripts/decision_art_sources/` to rebuild them; `scripts/kehillah_decision_art.py` skips a source it cannot find and leaves its .dds alone.

## What still needs Daniel's eye in the game

1. The rows of all 43 in the decision list. The crops were checked only by cutting the pictures the way the list does.
2. **The charter** is in two kinds of row: Ask for a Head of the Jews and Secure Construction Permission show the top, Establish and Abolish show the middle. The seal should be visible in both, but the top row cuts its lower edge.
3. **Step Down in the Middle East** shows a family arriving by boat and being greeted. It can pass for a farewell, but the caravan (`settlers_mena`) may be plainer.
4. **Sameness:** eight recovery and aftermath decisions now share the morning after, and the four trial decisions share the cart. Several show at once.
5. **Do Teshuvah, Sacred Verse and Remember Those Who Endured** stand in one group with the same empty synagogue.
6. **Restore the Exilarchate** shares the academy courtyard with Establish the Office of the Gaon, which nobody can see today.
7. **Left alone, still on a base-game picture:** Redeem Seized Books and Name the Messiah. Section 3.6 gives them none.

## The prompts

Painted through the Codex CLI with base-game decision pictures attached as style references. Every prompt began with this block:

> Paint one picture with your image generation tool. Make one image only, at the widest landscape size available.
>
> STYLE. The attached pictures show the style to match: a grand strategy game event illustration, wide cinematic digital painting, painterly with visible brushwork, realistic proportions, soft edges in the background. Match their brushwork and finish only. Do not copy their figures, buildings, layout or colors. Matte, worn, ordinary things, simply painted. Follow the light and colors given for this scene exactly; do not add amber lamplight, a sunset, glow, sparkle, floating dust or a brown wash.
>
> FRAMING. The picture will be cropped to 5:2 (very wide). It is often shown very small, as only a strip: sometimes from the top edge down to 47% of its height, sometimes from 26% to 74%, always flipped left to right. So the main object must stand large between 12% and 60% of the height, with its most telling part between 26% and 46%, in the middle of the picture from left to right. The rest is simple, quiet and still finished painting. Big, bold shapes that read when the picture is very small.
>
> THIS IS A PLACE WITH NOBODY IN IT. No people, no faces, no hands, no figures in the distance, no statues.
>
> PERIOD. The 11th to 13th century, in a plain town that could stand in Europe or on the Mediterranean.
>
> AVOID: any writing or lettering, open books, stars of any kind, crosses, church towers, minarets, domes, printed books, glass-chimney lamps, diamond-paned or large glass windows, clotheslines, coins, skulls, weapons, blood, fire, smoke, borders, captions, watermarks.

and ended with:

> OUTPUT. Only generate the image. Do not copy, move, open, check or edit any file, and run no commands. Then stop.

For the first three pictures below, the sentence "Matte, worn, ordinary things, simply painted" went on: "with broad, loose strokes and lost edges; the background is only suggested. It must not look like a clean 3D rendering or a photograph."

### 1. `book_cart` (second try; references `gdp_decision_great_plaza`, `ep3_decision_laamp_negative`)

> THE IDEA, at a glance: a great many heavy books have been taken away and are being carted through a city.
>
> THE SCENE. A wooden two-wheeled handcart stands alone in a wet city square very early in the morning, seen from the side at the height of its load, close enough that the load fills the middle of the picture. It is piled high and unevenly with thirty or forty thick, closed medieval manuscript volumes, each only as big as a man's forearm is long, so that the cart is clearly much larger than any book: worn leather bindings in dull ox-blood, green, tan and grey over wooden boards, with leather straps and small metal clasps, of different sizes, some lying flat and some tipped on their fore-edges, so that the pale blocks of parchment pages show. Two ropes are pulled tight over the heap and tied to the rails. Every book is closed, and the covers and spines are bare, scuffed and stained; few are red, most are tan, brown, grey or dull green. A corner of rough grey sackcloth has slipped off one side. The cart's two long handles rest on the ground to the right. Behind it, simple and out of focus, are the plain stone and plaster fronts of an empty square with closed shutters. The cobbles are wet from the night's rain and hold flat grey reflections. Cold, clear light just after dawn, a pale lemon-grey sky, cool blue-grey stone; the leather of the books is the only warm color.

The first try had a dozen books as big as chests.

### 2. `morning_after` (second try; references `pam_pre-romanesque_church_exterior`, `decision_castle_view`)

> THE IDEA, at a glance: something bad happened here in the night, it is over, and people have already begun to repair it.
>
> THE SCENE. A quiet narrow lane of low plaster and timber houses, seen straight on, early on a fresh, clear morning. In the middle of the picture, large, is the heavy old wooden door of a house in a stone frame, made of upright planks. It has just been mended by a carpenter: three of its upright planks, side by side, are new, pale and freshly sawn, fitted in among the old dark grey ones at the same level, held by new iron nails and two old iron strap hinges. So the light patch in the dark door is the first thing one sees. Nothing is nailed across the door: it is a working door again, and it stands a hand's breadth open, with a warm, dim hallway behind it. A new iron ring handle hangs on it. To the left of the door a stack of long new timber beams leans against the wall at a slant, reaching as high as the lintel. To the right of the door a twig broom leans beside a small neat heap of swept-up splinters and broken roof tiles. On an iron bracket by the door frame a small clay oil lamp still burns with a tiny flame, almost lost in the daylight. One shutter above hangs crooked. The wall is whitewashed and a little scuffed. Clean, cool morning light from the left, soft blue shadow in the lane, pale blue sky at the end of it, a fig tree or vine putting out green leaves over a wall. Calm and hopeful, not a ruin: nothing burnt.

In the first try the new planks were nailed across the door, so the house looked boarded up.

### 3. `charter` (second try; references `decision_realm`, `decision_castle_view`)

> THE IDEA, at a glance: a ruler has granted a right, in writing and under seal.
>
> THE SCENE. A close view across a plain, scrubbed oak table in a bare whitewashed stone room, seen from a low angle, so that the things on the table stand up against the wall behind. In the upper middle of the picture, large, a small, narrow parchment charter, folded several times into a thick, stiff packet with crisp creases and slightly yellowed, uneven edges, stands leaning upright against a small closed wooden box on the table. Only its blank outer side shows, with no marks on it at all. It is held shut by a plaited green and undyed silk cord wound round its middle, and on the cord, lying flat against the front of the packet, hangs a big round seal of dark green wax, as broad as a hand, catching the light. THE CENTER OF THE SEAL IS EXACTLY 36% OF THE WAY DOWN FROM THE TOP OF THE PICTURE, and the seal is about a quarter of the picture's height across: the whole seal lies in the upper half. The table top begins only at about 62% of the height; pressed into it is only a worn, simple shape of a castle gate, without letters. Beside the packet stand a dark ox-horn of ink in a wooden block, two trimmed goose quills lying flat, a small penknife and a lump of unused wax on a dish. Behind the table a tall, narrow, round-arched window set high in the thick wall lets in a broad shaft of cool white daylight, which falls on the seal and the parchment. The rest of the wall is empty and in soft grey shadow. Colors: chalk white, cool grey, honey-pale oak, bottle green.

In the first try the seal hung too low for the list.

### 4. `loaded_quay` (first try; references `gdp_republic_trade_ships`, `ep3_decision_city`)

> THE IDEA, at a glance: goods are waiting on the quay to be loaded, and someone is keeping the accounts.
>
> THE SCENE. A stone quay in a Mediterranean harbor at midday, with a breeze. In the middle of the picture, large and close, stands a heap of cargo: three big bales of cloth sewn into undyed canvas and roped crosswise, one of them split at a seam to show folded madder-red and indigo cloth; four tall, unglazed clay jars with stoppered necks standing in a row; a low iron-bound chest. On top of the nearest bale, high up and easy to see, lies a thick, closed account book in limp brown leather tied with a thong, with a reed pen tucked under the thong. Directly behind the cargo a broad-beamed wooden merchant ship lies moored side-on, its curved plank hull and stern filling the background, its mast and furled sail rising out of the picture; a gangplank runs from the quay to its rail. Thick mooring ropes run to a stone bollard at the right. Beyond, a strip of bright blue-green water and a low, hazy, bare shoreline. Fresh, bright noon light with short shadows, turquoise water, bleached stone, white-grey clouds. Nobody is there: it is the midday rest.

### The two reframed pictures

Each was given its own raw painting of 23 December. The Middle Eastern one:

> Edit the attached picture with your image generation tool. Make one image only, at the same very wide size (5:2).
>
> Keep the scene exactly as it is: the same two men, faces, poses, clothes, books, gate, courtyard, students, tree, colors, light and brushwork. Change only the framing: step back a little, so that everything is about four fifths of its present size, and show more of the courtyard above the heads. The top of the green-robed man's turban and the top of the traveller's head must be 27% of the way down from the top of the picture. In the added space above there are only the upper part of the brick arch, the brick wall with its bands of turquoise tile, the crown of the pomegranate tree and a little pale blue sky. No new people or objects, no domes, no minarets, no readable lettering.
>
> OUTPUT. Only generate the image. Do not copy, move, open, check or edit any file, and run no commands. Then stop.

The European one was the same, with the hall's own things named instead of the courtyard's.
