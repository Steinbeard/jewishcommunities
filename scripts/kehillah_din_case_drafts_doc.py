"""Writes docs/spec/2026-12-30-bet-din-case-drafts.md, the reading copy of the Bet Din case flow, from the case data.

Run it after any change to a flow=dict(...) block. The note at the head of the page is NOTE, below; everything under it
is the data's own text, with a role in brackets where the game puts a name. Leaves out DONE, the cases reviewed before.
"""
import re
from pathlib import Path

import kehillah_generate_din_flow as flow
from kehillah_din_ruling_verdict_titles import VERDICTS

DOC = Path(__file__).resolve().parents[1] / "docs/spec/2026-12-30-bet-din-case-drafts.md"
DONE = (32, 61, 116)

# Who stands in brackets, by case and scope: the litigants first, then the others of the cast.
ROLES = {
    2: dict(a="the wife", b="the brother-in-law", husband="the missing husband"),
    4: dict(a="the wife", b="the husband", brother="her brother"),
    5: dict(a="the mother", b="the man who read it", son="the boy"),
    7: dict(a="the family’s spokesman", b="the householders’ spokesman", captive="the captive"),
    11: dict(a="the slaughterer", b="the host", witness="the other witness"),
    13: dict(a="the claimant who knew the knots", b="the claimant who knew the coins"),
    14: dict(a="the goose’s owner", b="the slaughterer"),
    15: dict(a="the mikvah keeper", b="the donor"),
    16: dict(a="the son", b="the girls’ uncle", father="the dead father", girl1="the older girl", girl2="the younger girl"),
    18: dict(a="the traveler", b="the fund’s keeper"),
    21: dict(a="the scholar", b="the old member"),
    23: dict(a="the mother", b="the father", girl="the girl", newwife="the new wife"),
    27: dict(a="the lender", b="the borrower"),
    28: dict(a="the lord’s lender", b="the assessor", lord="the lord"),
    29: dict(a="the new keeper", b="the man who was not asked"),
    31: dict(a="the porters’ leader", b="the sunrise leader"),
    33: dict(a="the tanner", b="the neighbor"),
    37: dict(a="the pepper’s owner", b="the merchant who sailed"),
    44: dict(a="the rabbi’s spokesman", b="the reader’s friend", reader="the old reader"),
    47: dict(a="the synagogue’s bookkeeper", b="the objector", carter="the carter"),
    66: dict(a="the wine’s owner", b="the witness"),
    67: dict(a="the shofar blower", b="the accuser"),
    68: dict(a="the stallholder", b="the rival", partner="the partner"),
    69: dict(a="the cantor", b="the returning trader", othertown="the other town"),
    72: dict(a="the baker", b="the doubter"),
    74: dict(a="the scribe", b="the fund’s keeper"),
    75: dict(a="the builder", b="the neighbor"),
    76: dict(a="the refugee", b="the elder"),
    79: dict(a="the lender", b="the borrower", levi="the witness"),
    80: dict(a="the owner of the new roof", b="the loser of the house", levi="the first judge"),
    100: dict(a="the creditor", b="the debtor", lord="the lord"),
    105: dict(a="the weaver’s wife", b="the accused woman", husband="the weaver", witness="the neighbor who listened"),
    106: dict(a="the aunt", b="the uncle", boy="the boy"),
    109: dict(a="the seller", b="the buyer"),
    114: dict(a="the convert", b="the bride’s kinsman", bride="the bride"),
    115: dict(a="the slaughterer", b="the kohen"),
    117: dict(a="the accuser", b="the kohen", bride="the bride"),
}
WORDS = {"GetSheHe": "he/she", "GetHerHis": "his/her", "GetHerHim": "him/her", "GetHerselfHimself": "himself/herself", "GetWomanMan": "man/woman", "GetAge": "[age]"}
CONCEPTS = {"kohen_lower": "kohen", "sefer_torah": "Sefer Torah", "ribbit_interest": "interest"}
SKILL = {"diplomacy": "Diplomacy", "stewardship": "Stewardship"}
PRICE = {"chest": "gold from the community chest", "purse": "gold of your own", "name": "some of your prestige"}
TOKEN = re.compile(r"\[(kbd|kehillah)_(\w+)(?:\.([\w.]+))?(?:\|\w)?\]|\b(JUDGE|KEEPER)\b")

NOTE = """\
# The Bet Din: drafts of the other thirty-seven cases

**Status: Draft for review, second pass** (2026-12-30)

Three cases (the refugees, the missing Torah scroll, the funeral under the kohen’s window) already play in the new way. These are the other thirty-seven cases that the court can draw, in the order of their numbers. The descriptions and the answers are the ones in the game now. Everything under them is new.

**How to read it.** You are the head of the court, and “I” in a verdict is you. [The judge] is the colleague who objected. For each answer you see what a colleague says for it and against it, and what he replies when you have argued with him. *Unmoved* is also what he says if you simply stand by your answer. The arrangement is the thing you can go and do in person, and its two outcomes open the verdict. After that comes what happened, and one line for the loser, who accepts it or keeps the grudge. If your ruling reconciles the two sides, one more line follows, and a different one takes its place if the loser becomes your friend. A name in brackets is a person whom the game names.

**What the second pass changed.** An editor who had not written the drafts read them, and rewrote 472 of the 1,554 pieces.

- **The jokes.** By the editor’s own count, one line in three ended on a dry turn, and every judge had the same quick tongue. It is now about one in eight. The two colleagues’ objections, which you read together, never both end that way.
- **The judges.** More of them are now afraid, sorry, angry, slow or simply practical, and some take a long sentence to say it. The clipped last sentence (“Close it.” “Pour them.”) is about half as common.
- **The arrangements that fail.** Most of them used to end with a retort from [the judge]. Now he more often has a reason, or the visit itself goes badly.
- **Three cases have new text almost throughout:** the lord’s letter (28), the pepper cargo (37) and the witness who changed his story (79). In each, somebody now has something to lose.
- **The law.** Nine doubtful claims were made modest or taken out.
- **Contradictions.** Lines that could not stand together were mended. So were objections that did not fit a judge who preferred the third answer.

**The ten lines the editor would most like your opinion on**

1. *The Agunah’s Plea, 1:* “I was taught otherwise, and it frightens me. Write down exactly what the boatman said, the bank as well, and I will sign it.” The judge now knows how bold this is. Is he still too easily won?
2. *The Recalcitrant Husband, 1:* when you sit with him before the ban, [the husband] weeps and still will not write the bill. Do you want him pitied?
3. *A Captive’s Ransom, 1:* “And the one after him will cost eight, and some other mother will be told that the chest is empty. I cannot.” The shorter line was sharper. This one says whom he is thinking of.
4. *The Letter Under the Lord’s Seal, 1:* [the lord’s lender] has no coin in the house, “because the lord has it”, and pays with a ring. It makes the richest person in the quarter less safe than the case suggests.
5. *The Letter Under the Lord’s Seal, 3:* “My father used to take off his hat to that man’s dog.” It is a joke, and I kept it because he is ashamed.
6. *The Pepper Cargo’s Sea Loss, 1:* [the merchant who sailed] “had to stop once and begin again” in the oath. It hints at guilt and settles nothing. Is that too much of a hint?
7. *The Reader’s Disputed Accent, 1:* “You were correcting his vowels while he sat there. He heard you.” Several angry judges now accuse you of something that you did not choose to do. Is that fair to the player?
8. *The Cracked Shofar, 2:* “People will be listening for the crack tomorrow. I know that I shall, God forgive me.”
9. *The Witness Who Changed His Story, 3:* the money is settled, and [the witness] stays behind to ask whether we believed him. The story has moved from the silver to him.
10. *The Accusation of Sorcery, 3:* “It is unjust, and I would still sleep better if she were out of that street tonight.” The first writer asked about this one too. I left it alone, because he should be ashamed of it.

This page is written by `scripts/kehillah_din_case_drafts_doc.py` from the case data. Change the data and run it again; do not edit the page.
"""


def shown(n, text):
    """The text as a reader sees it, with roles for names."""
    def put(m):
        begins = re.search(r"(?:^|[.?!]”? |\n|“)$", text[:m.start()])
        if m[1] == "kehillah":
            return CONCEPTS.get(m[2], m[2].replace("_", " "))
        if m[4]:
            word = {"JUDGE": "the judge", "KEEPER": "the treasurer"}[m[4]]
        elif m[3] in WORDS:
            return WORDS[m[3]].capitalize() if m[0].endswith("|U]") else WORDS[m[3]]
        else:
            word = ROLES[n][m[2].removeprefix("litigant_")]
        return f"[{word[0].upper() + word[1:] if begins else word}]"
    return TOKEN.sub(put, text)


def answer(n, k, a):
    f, r, p = a["flow"], a["flow"]["arrange"], a["flow"]["party"]
    say = lambda text: f"“{shown(n, text)}”"
    who = "KEEPER" if p["who"] == "keeper" else f"[kbd_litigant_{p['who']}.GetFirstName]"
    return "\n\n".join([
        f"### {k}. {VERDICTS[n][k - 1]}",
        f"**The answer:** {shown(n, a['line'])}",
        "**A colleague who agrees:**",
        "\n".join(f"- {say(x)}" for x in f["agrees"]),
        "**A colleague who objects:**",
        f"- {say(f['objects'][0])}\n- {say(f['objects'][1])} *(when both object)*",
        "**His reply:**",
        f"- *Won over:* {say(f['won'])}\n- *Unmoved:* {say(f['held'])}\n- *Angered:* {say(f['soured'])}",
        f"**The arrangement:** {shown(n, r['label'])}",
        f"{shown(n, r['tip'])}. Tests your {SKILL[r['skill']]}. Costs {PRICE[r['price']]}.",
        f"- *It works:* {shown(n, r['yes'])}\n- *It does not:* {shown(n, r['no'])}",
        "**The verdict:**",
        "\n".join(f"- *{label}:* {shown(n, x)}" for label, x in (
            ("What happened", f["outcome"]), (f"{shown(n, who)} accepts it", p["accept"]), ("They are reconciled", p["peace"]),
            ("Or you make a friend", p["more"]), ("If the grudge stays", p["grief"]))),
    ])


def text():
    out = [NOTE.strip()]
    for c in flow.flow_cases():
        n = c["n"]
        if n in DONE:
            continue
        # Where the first screen has a form for each office a party may hold, the last is the one for no office.
        desc = c["desc"] if isinstance(c["desc"], str) else c["desc"][-1][1]
        out += [f"## {c['title']}", f"*Case {n}*", shown(n, desc)] + [answer(n, k, a) for k, a in enumerate(c["answers"], 1)]
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    DOC.write_text(text(), encoding="utf-8", newline="\n")
    print(DOC)
