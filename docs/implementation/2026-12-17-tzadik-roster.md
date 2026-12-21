# Tzadik roster

**Status: Built 2026-12-17; Mary/Rachel burial fixed 2026-12-18. Six of seven seen registering in game; the Rachel fix is not yet verified in game.** Supersedes the
registry parts of the [2026-11-15 ancestral tombs note](2026-11-15-ancestral-tombs.md)
and its 2026-12-15 repair.

## Why nothing registered

A province holds at most one saint (vanilla `pam_saint_triggers.txt`), and vanilla
gives Jerusalem to Mary. Every earlier registration fell back to Jerusalem and was
rejected with no error. A control run on 2026-12-17 showed that Rabbinic Judaism
accepts an existing saint, while a first registration in Jerusalem fails.

## Roster

| Tzadik | Province | Location shown | Faiths |
|---|---|---|---|
| Avraham | 5966 (Hebron) | yes | rabbinic_faith, karaism, samaritan, haymanot, malabarism, kabarism |
| Rachel | 5965 (Jerusalem, nearest Bethlehem) | yes | rabbinic_faith, karaism, samaritan, haymanot, malabarism, kabarism |
| Yosef | 5964 (Nablus (Shechem)) | yes | rabbinic_faith, karaism, samaritan, haymanot, malabarism, kabarism |
| Ezekiel | 5992 (Kufa, for al-Kifl) | yes | rabbinic_faith, karaism, haymanot, malabarism, kabarism |
| Esther | 4333 (Hamadan) | yes | rabbinic_faith, karaism, haymanot, malabarism, kabarism |
| Shimon bar Yochai | 5960 (hidden slot, Acre for Meron) | no | rabbinic_faith, malabarism, kabarism |
| Anan | 4828 (Baghdad, a best guess) | yes | karaism |

Daniel's choices (2026-12-17): these figures; Anan for the Karaites; no official
entry or grave for Moshe, Miriam, Aharon, Yitzchak or Yaakov, who keep the trait.
Sarah, Rivkah, Leah, Devorah and Akiva are treated the same way. Mordechai, Daniel,
Chaggai, Zechariah and Malachi are new characters with the trait only.

Shimon bar Yochai is withheld from Karaites and Haymanot, who do not follow the
rabbinic sages. Samaritans have Avraham, Rachel and Yosef.

Hebron has no holding before 1178, so a temple holding is added by script at start.
Only Rachel and Machpelah have travel sites; the others are registry entries.

## Mary moved to Ephesus

**2026-12-18 correction:** the start-up script did not work. `remove_saint` does not
clear a burial, so the engine logged `already buried in 'Jerusalem' ... ignoring
location 'Ephesos'` and Rachel was the only tzadik left out of the registry. The mod now
carries a copy of vanilla's `history/characters/saints.txt` (1.21.1.1) in which only
Mary's burial differs, and the script is gone. Re-copy the file after game updates.

Ephesus has no holding in 867, and a burial needs one, so Mary uses Smyrna (745)
in that start and Ephesus (746) otherwise. Her location stays hidden in the interface.

The same log showed `consume_saint_relic_charge` failing 18,000 times: a dead saint
cannot spend their own charges. `add_saint` now registers each tzadik with
`charges = 0` instead.

Burials are fixed when a campaign starts, so this needs a new game.

## To verify

On a fresh 867 start: `event kehillah_ancestral_tombs_debug.2`, then look for
`NOT REGISTERED` in `debug.log`. Check Hebron has a temple, the Tzadikim list in
each Jewish faith, and that Rachel's card shows Jerusalem, Shimon's shows no location, and Mary is
still a Christian saint.
