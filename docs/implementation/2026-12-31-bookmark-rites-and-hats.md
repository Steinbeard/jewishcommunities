**Status: BUILT 2026-12-31, NOT SEEN IN GAME. The bookmark cards name each leader's own rite, and sixteen leaders wear a hat. Needs a restart.** Daniel's request.

# Bookmark rites and hats

## Rites

Every Rabbinic card said Minhag Bavel. Play was right: the other rites are made by script after the lobby (`kehillah_synod_effects.txt`). The card shows only the key in the bookmark's `religion =` line, which the game's format notes call a localization key. Each line now names the rite the leader has from the first day:

| Rite | Cards |
|---|---|
| Minhag Yerushalmi | Moshe ben Asher (Tiberias), Shefatya (Oria), Kalonymus (Lucca), all 867 |
| Minhag Ashkenaz | Yitzhak ha-Levi, Rashi, the Ri, Yehuda he-Hasid, Petachya |
| Minhag Sepharad | Yehosef ibn Naghrilla, the Rif, the Rambam, the Raavad, Yosef ibn Shoshan |
| Minhag Bavel | Amram Gaon, Natan of Kairouan, Eldad, David ben Chizkiyahu, Shmuel ben Eli |

If the start scripts change a leader's rite, change his card too.

## Hats

The portraits were captured on 2026-11-16, before the leaders' caps. Headgear was set by hand to what the cap rules allow at each seat. Clothes changed only where the region dresses otherwise (Granada, Fez, Sura, Tiberias, Oria, Kairouan, Fustat, Baghdad, Toledo).

| Card | Headgear |
|---|---|
| Yitzhak ha-Levi, the Ri, Rashi, Kalonymus, Yosef ibn Shoshan | Western cap or hat of the period |
| The Raavad | Hood |
| Yehuda he-Hasid | Pointed hat, stiff brim |
| Petachya | Pointed hat, soft cap |
| Shefatya | Byzantine commoner's hat |
| Yehosef ibn Naghrilla | Iberian wrap |
| Amram, Moshe ben Asher, the Rambam, Shmuel ben Eli | Plain turban |
| The Rif, Natan of Kairouan | Berber headgear |

David and the Khagan keep the headgear they had. Eldad stays bareheaded: he leads no community, so the cap rules do not reach him.

Where the rules offer several caps, the game picks by chance, so a leader may wear another one in play. For an exact match, capture the portraits again (header of `kehillah_bookmark_portraits.txt`).

## To look at

1. The rite line on each card at 867, 1066 and 1178.
2. Each hat: it is there, coloured, and no hair pokes through.
3. The Rif and Natan: whether the Berber headgear suits them.
