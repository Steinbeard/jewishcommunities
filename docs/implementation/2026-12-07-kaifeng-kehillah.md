# Kehillah of Kaifeng

**Status:** Implemented in source, 2026-12-07. In-game verification pending.

The 1178 start places a small landless Kehillah in Kaifeng (`c_bianzhou`, whose capital is `b_kaifeng`), then under Jin rule. The 1489 stele dates the first synagogue to 1163, which the mod uses as the foundation of the organized community. Accounts differ on the settlers' arrival, so the 867 and 1066 bookmarks leave the title vacant. [Michael Loewe, “The Jewish Presence in Imperial China”](https://www.jhse.org/pre-2015articles/the-jewish-presence-in-imperial-china) and [Donald D. Leslie, “Kaifeng”](https://www.iranicaonline.org/articles/kaifeng/).

Yosef is a fictional merchant elder. Radhanite is the mod's existing culture for Iranian-speaking Jewish populations along the Silk Road. He starts knowing Chinese as well, a plausible reconstruction for a local merchant. Leslie notes similarities between the surviving Kaifeng liturgy, the Yemenite rite, and Maimonides' liturgy, and discusses a possible Babylonian origin. The start uses Minhag Bavli and the common Rabbinic faith on that basis.

The modest starting tier supplies a synagogue and a Beit Midrash. The opening library holds the Tanakh. Kaifeng's possession of works such as the Mishnah and Talmud is uncertain, so players acquire additional works through the usual library mechanics. [Aaron Demsky, “Some Reflections on the Names of the Jews of Kaifeng”](https://www2.kenyon.edu/Depts/Religion/Fac/Adler/Reln270/Judaism/Demsky%20-%20Kaifeng%20Jewish%20names.pdf).

## Live check

The session had no xTiger live controls, and Windows denied the CK3 process ownership check. The game was left alone.

Load the 1178 start as `d_kehillah_kaifeng` and advance three days. Run `event kehillah_kaifeng_debug.1` and verify both PASS lines in `debug.log`. Check Kaifeng in the community roster and confirm the charter points to the local county's realm. Run the same event in 867 and 1066 and confirm the title is vacant and absent from the roster.
