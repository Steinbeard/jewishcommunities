# Householder families on screen (2026-12-25)

**Status:** built, validator-clean; the Domain tab redone after Daniel saw the first version, not yet seen again. Daniel asked for it after the
Pressure tooltip work: no screen said who counts as a householder. Rules for who counts are
unchanged (`kehillah_householder_trigger`, [v30](../spec/v30-expulsion-and-householders.md)).

## What there is

- **Domain tab:** Families is a third square beside Pressure and Danger
  (`kehillah_dom_families_chip`, `gui/kehillah_domain_dashboard.gui`): how many there are, each
  head by name in the hover, and the list on a click. The Community Economy opens from a round
  button beside the Quarter card's own (`kehillah_dom_economy_button`). They replace the two wide
  buttons "View Community" and "Manage posts", which opened the same panel, so the "households"
  request behind the first one is gone. The first version was a row with the heads' portraits;
  Daniel saw it in the game the same day: rough, a black icon (flat icons are masks and need
  `button_icon` to colour them), and tall enough to bring back the tab's scrollbar.
- **Community Economy:** a fourth box, "Families", beside Work or study, Without work and Vacant
  posts (`scripts/templates/kehillah_workplace_gui.txt`, generated).
- **The list:** `gui/kehillah_families_window.gui`, opened from both. Each head with his house,
  calling, council seat or post, and how many of his family are at court.
- **On a courtier:** `kehillah_household_member_modifier` ("Member of a Prominent Household"), a
  marker with no effects that names the family's head. Heads keep Ba'al Bayit. The hover of "Your
  Courtier" in the character window also says it, and says when someone is of no prominent family
  yet or is of the leader's own family.

## Choices made here

- A wife is of her husband's family, not her father's. This is only for the marker and the count
  of people; the register still goes by dynasty house.
- Someone of no prominent family gets no modifier, only the line in the hover: half the court
  would carry it.
- The marker is kept by `kehillah_household_refresh_effect` (each quarter, and whenever the
  Economy panel or the list opens). When a family's head changes, its people are marked again so
  that the text names the new one.
- The Economy panel's `kehillah_businesses_tab` switch is still set and cleared but nothing reads
  it. Left alone.
