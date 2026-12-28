# Ashkenazi family names

**Status:** built 2026-12-28; not checked in the game.

The Ashkenazi list was mostly bare town names. Towns now go by the Hebrew name their Jews used, with no "of". "Ha-" is gone from the callings. Later surnames, colours and animals are added. Epstein is left out on purpose.

The list is in `common/culture/name_lists/kehillah_israelite_names.txt`, the same for new houses and cadet branches. The texts are in `localization/english/dynasties/kehillah_dynasty_pool_l_english.yml`.

- No base-game text was changed. Many old town keys (`dynn_Sens`, `dynn_York`) also name Christian houses of the base game, so those towns have new keys of ours.
- Hebrew forms were checked by web search, mainly on Hebrew Wikipedia's pages for the scholars called after the towns. Gross's *Gallia Judaica* was only readable in part: its scan garbles the Hebrew. The spelling in Latin letters is ours.
- Texts of dropped names stay in the localization, so that houses in old saves still show a name.

| Kind | Names |
|---|---|
| family | 6 |
| place | 59 |
| English byname | 4 |
| later surname | 19 |
| colour | 5 |
| animal | 12 |
| occupation | 10 |
| All | 115 |

## The names

| Old | New | Key | Kind | Source or note |
|---|---|---|---|---|
| Kalonymus | Kalonymus | `dynn_Qalonimus` | family | unchanged |
| Yitzhaki | Yitzhaki | `dynn_Yitzhaki` | family | unchanged; Rashi's house uses it |
| Binyamin | Binyamin | `dynn_Binyamin` | family | unchanged |
| Mose | Mose | `dynn_Mose` | family | unchanged |
| Steinberg | Steinberg | `dynn_Steinberg` | family | unchanged (vanity) |
| Schuster | Schuster | `dynn_Schuster` | family | unchanged |
| Speyer | Shpira | `dynn_Speyer` | place | Speyer: שפירא, he.wikipedia: German Jewry, Tosafists |
| Mainz | Magentza | `dynn_Magentza` | place | Mainz: מגנצא, he.wikipedia: German Jewry |
| (new) | Vermaiza | `dynn_Vermaiza` | place | Worms: ורמיזא, he.wikipedia: German Jewry; ShUM sites pages |
| Cologne | Kolonia | `dynn_Cologne` | place | Cologne: קולוניא, he.wikipedia: Cologne |
| Bonn | Bona | `dynn_Bonn` | place | Bonn: בונא (Ephraim of Bonn), he.wikipedia: Bonn |
| Regensburg | Regenshburg | `dynn_Regenshburg` | place | Regensburg: רגנשבורג (Petachiah, Ephraim), he.wikipedia: Petachiah |
| Würzburg | Virtzburg | `dynn_Wurzburg` | place | Würzburg: וירצבורג, he.wikipedia: Würzburg; the ordinary Hebrew spelling |
| Rothenburg | Rothenburg | `dynn_Rothenburg` | place | Hebrew רוטנבורג is the same name; unchanged |
| Metz | Mitz | `dynn_Mitz` | place | Metz: מיץ (Eliezer of Metz), he.wikipedia: Tosafists |
| Bamberg | Bamberg | `dynn_Bamberg` | place | Hebrew במברג is the same name; unchanged |
| Magdeburg | Magdeburg | `dynn_Magdeburg` | place | Hebrew מגדבורג is the same name; unchanged |
| (new) | Nirnberg | `dynn_Nirnberg` | place | Nuremberg: נירנברג (Yedidyah of Nuremberg), he.wikipedia: Moed Katan |
| (new) | Erfurt | `dynn_Erfurt` | place | Hebrew ארפורט (Hillel of Erfurt), he.wikipedia: Erfurt |
| (new) | Merzburg | `dynn_Merzburg` | place | Merseburg: מרזבורק (Menahem of Merseburg), he.wikipedia: Menahem |
| (new) | Dura | `dynn_Dura` | place | Düren: דורא (Isaac of Düren, Shaarei Dura), he.wikipedia: Isaac of Düren |
| Vienna | Vienna | `dynn_Vienna` | place | plain: no Hebrew form confirmed in the search |
| (new) | Praga | `dynn_Praga` | place | Prague: פראגא, he.wikipedia: Tosafists |
| (new) | Bihem | `dynn_Bihem` | place | Bohemia: ביהם, he.wikipedia: Tosafists |
| Chernigov | Chernigov | `dynn_Chernigov` | place | plain: no Hebrew form confirmed |
| (new) | Lotir | `dynn_Lotir` | place | Lotharingia: חכמי לותיר, the sages of Lotir, he.wikipedia: Lotharingia |
| (new) | Ashkenazi | `dynn_Ashkenazi` | place | Hebrew adjective: of Ashkenaz |
| Sens | Shantz | `dynn_Shantz` | place | Sens: שאנץ, שנץ (Samson of Sens), he.wikipedia: Samson of Sens |
| Ramerupt | Ramerug | `dynn_Ramerug` | place | Ramerupt: רמרוג (Rabbenu Tam), he.wikipedia: Ramerupt |
| Dampierre | Danpira | `dynn_Danpira` | place | Dampierre: דנפירא (Ri the Elder), he.wikipedia: Isaac of Dampierre |
| Troyes | Troyish | `dynn_Troyish` | place | Troyes: טרוייש, he.wikipedia: Troyes |
| Coucy | Kutzi | `dynn_Kutzi` | place | Coucy: קוצי (Moses of Coucy), he.wikipedia: Tosafists |
| Corbeil | Korbil | `dynn_Korbil` | place | Corbeil: קורביל (Isaac, Peretz), he.wikipedia: Corbeil |
| Joigny | Yoani | `dynn_Yoani` | place | Joigny: יואני (Yom Tov of Joigny), he.wikipedia: Yom Tov |
| Orleans | Orlinsh | `dynn_Orlinsh` | place | Orléans: אורליינש, he.wikipedia: Orléans, Jacob of Orléans |
| Paris | Paris | `dynn_Paris` | place | Hebrew פריש, פריז; unchanged, since "Parish" would mislead |
| Falaise | Pleiza | `dynn_Pleiza` | place | Falaise: פלייזא (Samson, Yom Tov), he.wikipedia: Samson of Falaise |
| Chinon | Kinon | `dynn_Chinon` | place | Chinon: קינון (Samson of Chinon), he.wikipedia: Samson of Chinon |
| Vitry | Vitry | `dynn_Vitry` | place | Hebrew ויטרי is the same name; unchanged |
| Melun | Melun | `dynn_Melun` | place | Hebrew מלון is the same name; unchanged |
| Pontoise | Pontaiza | `dynn_Pontoise` | place | Pontoise: פונטייזא (Moses of Pontoise), he.wikipedia: Moses of Pontoise |
| Auxerre | Altzora | `dynn_Altzora` | place | Auxerre: אלצורא, he.wikipedia: Auxerre |
| Touques | Tukh | `dynn_Touques` | place | Touques: טוך (Eliezer of Touques), he.wikipedia: Eliezer of Touques |
| Evreux | Ivra | `dynn_Ivra` | place | Évreux: איברא (Moses and Samuel), he.wikipedia: Évreux |
| Dreux | Droish | `dynn_Droish` | place | Dreux: דרויש (Solomon of Dreux), he.wikipedia: Solomon of Dreux |
| Beaugency | Balgentzi | `dynn_Beaugency` | place | Beaugency: בלגנצי (Eliezer), he.wikipedia: Eliezer of Beaugency |
| Chartres | Kartrash | `dynn_Kartrash` | place | Chartres: קרטרש (Joseph of Chartres), he.wikipedia: Yom Tov of Joigny |
| Clisson | Kalson | `dynn_Clisson` | place | Clisson: קלצון (Joseph of Clisson), he.wikipedia: Joseph of Clisson; Gross names the town |
| Rouen | Rodom | `dynn_Rouen` | place | Rouen: Rodom, Golb, The Jews of Medieval Rouen |
| Le Mans | Mansh | `dynn_Le_Mans` | place | Le Mans: מנש, he.wikipedia: German Jewry |
| (new) | Bloish | `dynn_Bloish` | place | Blois: בלויש, he.wikipedia: German Jewry |
| Toul | Toul | `dynn_Toul` | place | plain: the Hebrew in Gross could not be read |
| Verdun | Verdun | `dynn_Verdun` | place | plain: no Hebrew form confirmed |
| Joinville | Joinville | `dynn_Joinville` | place | plain: the Hebrew in Gross could not be read |
| (new) | Tzarfati | `dynn_Tzarfati` | place | Hebrew adjective: of France |
| London | Londres | `dynn_Londres` | place | London: לונדריש (Moses of London), he.wikipedia: Moses of London; "de Londres" in the rolls (Jacobs) |
| Lincoln | Nicole | `dynn_Nicole` | place | Lincoln: Berechiah de Nicole, Jewish Encyclopedia; ניקולא in he.wikipedia: Berechiah |
| Norwich | Norgitz | `dynn_Norwich` | place | Norwich: נורגיץ, Meir of Norwich's own acrostic |
| York | Everwic | `dynn_Everwic` | place | York: "Isac on Everwic" (Jacobs); a Norman form, no Hebrew one confirmed |
| Bristol | Bristowe | `dynn_Bristowe` | place | Bristol: "Samuel le Pointur de Bristowe" (Jacobs); a Norman form |
| Canterbury | Canterbury | `dynn_Canterbury` | place | plain: written in the Hebrew deeds, but the scan could not be read |
| Gloucester | Gloucester | `dynn_Gloucester` | place | plain: a byname in the English rolls |
| Winchester | Winchester | `dynn_Winchester` | place | plain: a byname in the English rolls |
| Northampton | Northampton | `dynn_Northampton` | place | plain: a byname in the English rolls |
| Oxford | Oxford | `dynn_Oxford` | place | plain: a byname in the English rolls |
| le Blund | le Blund | `dynn_Blund` | English byname | unchanged |
| l'Eveske | l'Eveske | `dynn_Eveske` | English byname | unchanged |
| Peitevin | Peitevin | `dynn_Peitevin` | English byname | unchanged |
| Lombard | Lombard | `dynn_Lombard` | English byname | unchanged |
| Treves | Treves | `dynn_Treves` | later surname | Trier or Troyes; 14th century (JewishGen) |
| Wormser | Wormser | `dynn_Wormser` | later surname | Worms |
| Shapira | Shapiro | `dynn_Shapiro` | later surname | Speyer |
| (new) | Mintz | `dynn_Mintz` | later surname | Mainz |
| (new) | Dreyfus | `dynn_Dreyfus` | later surname | Trier |
| (new) | Landau | `dynn_Landau` | later surname | Landau; 15th century (JewishGen) |
| (new) | Bacharach | `dynn_Bacharach` | later surname | Bacharach |
| (new) | Oppenheim | `dynn_Oppenheim` | later surname | Oppenheim |
| (new) | Auerbach | `dynn_Auerbach` | later surname | Auerbach; 15th century (JewishGen) |
| (new) | Halpern | `dynn_Halpern` | later surname | Heilbronn |
| (new) | Ginzburg | `dynn_Ginzburg` | later surname | Günzburg; 16th century (JewishGen) |
| (new) | Weil | `dynn_Weil` | later surname | Weil der Stadt (Jacob Weil, about 1400) |
| (new) | Wertheim | `dynn_Wertheim` | later surname | Wertheim; town link from general knowledge, not confirmed in the search |
| (new) | Frankfurter | `dynn_Frankfurter` | later surname | Frankfurt |
| (new) | Fuld | `dynn_Fuld` | later surname | Fulda |
| (new) | Bingen | `dynn_Bingen` | later surname | Bingen |
| (new) | Katzenellenbogen | `dynn_Katzenellenbogen` | later surname | Katzenelnbogen; 16th century (JewishGen) |
| (new) | Luria | `dynn_Luria` | later surname | 14th century (JewishGen); the town is uncertain |
| Ballin | Ballin | `dynn_Ballin` | later surname | unchanged; stood among the callings |
| (new) | Gruen | `dynn_Gruen` | colour | surname |
| (new) | Braun | `dynn_Braun` | colour | surname |
| (new) | Weiss | `dynn_Weiss` | colour | surname |
| (new) | Schwartz | `dynn_Schwartz` | colour | surname |
| (new) | Roth | `dynn_Roth` | colour | surname |
| (new) | Ber | `dynn_Ber` | animal | bear, the kinnui of Issachar |
| (new) | Hirsch | `dynn_Hirsch` | animal | deer, the kinnui of Naphtali |
| (new) | Wolf | `dynn_Wolf` | animal | wolf, the kinnui of Benjamin |
| (new) | Loew | `dynn_Loew` | animal | lion, the kinnui of Judah |
| (new) | Adler | `dynn_Adler` | animal | eagle; a Frankfurt house sign |
| (new) | Falk | `dynn_Falk` | animal | falcon; a house name |
| (new) | Gelfand | `dynn_Gelfand` | animal | elephant |
| (new) | Fuchs | `dynn_Fuchs` | animal | fox |
| (new) | Gans | `dynn_Gans` | animal | goose |
| (new) | Hahn | `dynn_Hahn` | animal | rooster; not confirmed in the search |
| (new) | Taub | `dynn_Taub` | animal | dove; not confirmed in the search |
| (new) | Strauss | `dynn_Strauss` | animal | ostrich; a house sign |
| ha-Sofer | Sofer | `dynn_HaSofer` | occupation | "ha-" dropped |
| ha-Chazzan | Chazzan | `dynn_HaChazzan` | occupation | "ha-" dropped |
| ha-Gabbai | Gabbai | `dynn_HaGabbai` | occupation | "ha-" dropped |
| ha-Melamed | Melamed | `dynn_HaMelamed` | occupation | "ha-" dropped |
| ha-Shammash | Shammash | `dynn_HaShammash` | occupation | "ha-" dropped |
| ha-Parnas | Parnas | `dynn_HaParnas` | occupation | "ha-" dropped |
| ha-Nakdan | Nakdan | `dynn_HaNakdan` | occupation | "ha-" dropped |
| (new) | Dayyan | `dynn_Dayyan` | occupation | judge |
| (new) | Darshan | `dynn_Darshan` | occupation | preacher |
| (new) | Rofe | `dynn_Rofe` | occupation | physician |

## Dropped

| Name | Why |
|---|---|
| Shapira | replaced by Shapiro; the house in `common/dynasties/ha_levi.txt` keeps its name |
| Trier | Treves and Dreyfus already stand for the town |
| Soissons | no Hebrew form confirmed, and the bare town name says little |
| Épernay | no Hebrew form confirmed, and the bare town name says little |
| Bray | no Hebrew form confirmed, and the bare town name says little |
| Brienne | no Hebrew form confirmed, and the bare town name says little |
| Château-Thierry | no Hebrew form confirmed, and the bare town name says little |
| Pont-Audemer | no Hebrew form confirmed, and the bare town name says little |
| Saumur | no Hebrew form confirmed, and the bare town name says little |
| Caen | no Hebrew form confirmed, and the bare town name says little |
| Coutances | no Hebrew form confirmed, and the bare town name says little |
| Meaux | no Hebrew form confirmed, and the bare town name says little |
| Vesoul | no Hebrew form confirmed, and the bare town name says little |
| Bourgogne | a region known as a French ducal house |
| Cambridge | one of many bare English towns |
| Colchester | one of many bare English towns |
| Chichester | one of many bare English towns |
| Bedford | one of many bare English towns |
| Worcester | one of many bare English towns |
| Hertford | one of many bare English towns |
| Fürth | its community is later than the Middle Ages |
| Kissingen | a small place, no Hebrew form confirmed |
| Kornbach | a small place, no Hebrew form confirmed |
| Heubach | a small place, no Hebrew form confirmed |

Bloch was considered and left out: it means a foreigner and does not come from a town.
