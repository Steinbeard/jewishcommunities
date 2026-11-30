**Status:** SOURCE BUILT 2026-11-29, at Daniel's request ("making all courtiers and not just Baalei batim eligible"). 32 focused checks pass and xTiger adds no finding. **Live-tested in part 2026-11-29** ([live sweep](../testing/2026-11-29-live-test-sweep.md)): a lowborn holder runs a post with no household livelihood or errors, post and office together, roster names, and seat isolation all PASS. Not run: picker blocking lines, non-Jewish exclusion. The checklist is at the end. **Supersedes** the eligibility rule in [household posts](2026-11-29-household-posts-and-experience.md) ("current adult non-leading Ba'al Bayit eligibility, one household post") and the matching rule in [family-operated businesses](2026-11-27-family-operated-businesses.md). Everything else in those specs stands: unpaid native positions, the two-year commitment, experience and output.

**Later revision, 2026-11-29:** [Resident work and household wealth](2026-11-29-resident-work-and-household-wealth.md) supersedes the family-wide employment/commitment limit, head-only counts, last-assignment livelihood and output-only treatment of unaffiliated workers below. The live results above describe the earlier revision only.

# Posts open to every courtier

## Rules

1. **Who may hold a post.** Any courtier of the leader who is a Jewish adult, free and able to work (`kehillah_business_worker_trigger`). That includes a householder's wife, sons and brothers, the leader's own kin, and lowborn courtiers. The leader cannot hold one, because the leader is not their own courtier.
2. **One post per person.** This applies to the fourteen household posts. A post and a [communal office](2026-11-29-communal-offices.md) may still be held together.
3. **Households keep their rules.** Suppose the holder belongs to one of this community's registered, non-ruling households, by `kehillah_business_household_member_of_trigger`:
   - The household gets the post's livelihood (`kehillah_household_assignment`), whichever member holds it. That is the wealth target, Affluence and Prosperity, as before.
   - The household's members share **one** post between them.
   - The household takes on the two-year commitment cooldown.
4. **Anyone else runs the premises for output only.** The post produces its goods, operating income and experience as usual. There is no household livelihood, and no household variable is touched. That includes a house registered in another community.
5. **AI.** The AI prefers a household member: +100 candidate score, and auto-staffing tries one first before taking anyone eligible. This keeps AI communities' household economy where it was.

## The player's choice

Staffing a post with a household member builds that family's wealth and the community's Prosperity. Staffing it with anyone else only fills the shop. Vacancy is therefore no longer limited by the 2–9 households, but households stay the better appointment.

## What else changed

- The Posts roster now shows the holder's own name rather than their house's name, since a holder may have no house.
- Text no longer says only a Ba'al Bayit may serve.
- "Available households" still counts unassigned household heads (`kehillah_business_householder_worker_trigger`, the old rule kept under a new name). It reads as "households who could still gain a livelihood".
- Staffing alerts fire whenever *anyone* eligible exists for a vacant post. They will now show more often, until every built post is filled.

## Open questions

- Should a person be allowed both a post and a communal office? They are allowed now, unchanged.
- Should the leader's spouse be excluded?
- Should non-Jewish courtiers (for example a Christian servant) ever be eligible? They are not now.

## Live checklist

1. Native picker for a post: a householder's son, the leader's brother and a lowborn courtier all appear. A non-Jewish courtier does not.
2. Appoint a householder's son. That household's Affluence row rises like before. Then try to appoint his father to a second post: blocked by "The members of a household share one post…".
3. Appoint a lowborn courtier. Goods and operating income appear. No household's wealth changes. The Posts roster shows their name with no blank or error.
4. Give one person a second post: blocked by "Holds no other post."
5. `error.log` stays clean after hovering the Posts pane and the picker.
