"""Writes docs/spec/2026-12-30-bet-din-case-drafts.md, the reading copy of the Bet Din case flow, from the case data.

Run it after any change to a flow=dict(...) block. The note at the head of the page is NOTE, below; everything under it
is the data's own text, with a role in brackets where the game puts a name.
"""
import re
from pathlib import Path

import kehillah_generate_din_flow as flow
from kehillah_din_flow_argued import ARGUED, HOW, OPEN
from kehillah_din_ruling_verdict_titles import VERDICTS

DOC = Path(__file__).resolve().parents[1] / "docs/spec/2026-12-30-bet-din-case-drafts.md"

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
    32: dict(a="the one who pleads for them", b="the storekeeper"),
    33: dict(a="the tanner", b="the neighbor"),
    37: dict(a="the pepper’s owner", b="the merchant who sailed"),
    44: dict(a="the rabbi’s spokesman", b="the reader’s friend", reader="the old reader"),
    47: dict(a="the synagogue’s bookkeeper", b="the objector", carter="the carter"),
    61: dict(a="the buyer", b="the messenger"),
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
    116: dict(a="the burial society’s head", b="the kohen"),
    117: dict(a="the accuser", b="the kohen", bride="the bride"),
}
WORDS = {"GetSheHe": "he/she", "GetHerHis": "his/her", "GetHerHim": "him/her", "GetHerselfHimself": "himself/herself", "GetWomanMan": "man/woman", "GetAge": "[age]"}
CONCEPTS = {"kohen_lower": "kohen", "sefer_torah": "Sefer Torah", "ribbit_interest": "interest"}
SKILL = {"diplomacy": "Diplomacy", "stewardship": "Stewardship"}
PRICE = {"chest": "gold from the community chest", "purse": "gold of your own", "name": "some of your prestige"}
TOKEN = re.compile(r"\[(kbd|kehillah)_(\w+)(?:\.([\w.]+))?(?:\|\w)?\]|\b(JUDGE|KEEPER)\b")

NOTE = """\
# The Bet Din: the forty cases

**Status: Draft for review, third pass** (2026-12-30)

These are the forty cases that the court can draw, in the order of their numbers, with everything that can be said in them. The descriptions and the answers are the ones in the game now. Everything under them belongs to the new way of playing.

**How to read it.** You are the head of the court, and “I” is you. [The judge] is the colleague who objected. A name in brackets is a person whom the game names.

- **At the bench.** *The case again* opens the second screen, so that you can follow it without the first. A sentence for each of you follows, made from *What it would do*: “I would call [the wife] a widow and let her marry again. Yitzhak would …”. Then come the objections.
- **His reply.** *Unmoved* is also what he says if you simply stand by your answer. *Hot* is for a colleague who is wrathful, impatient, arrogant, stubborn or vengeful, *soft* for one who is compassionate, craven, shy, humble or forgiving. The first line is for everybody else, and for one who is as much the one as the other.
- **When he is angered,** he first answers what you argued from. Those openings are in the table under this note, and *The matter* is what they call the case. His own line follows in the same breath.
- **The arrangement** is the thing you can go and do in person.
- **The verdict** says what was ruled (“By two votes to one, we ruled that …”), then what happened, then one line for the loser, who accepts it or keeps the grudge. If your ruling reconciles the two sides, one more line follows, and a different one takes its place if the loser becomes your friend.

This page is written by `scripts/kehillah_din_case_drafts_doc.py` from the case data. Change the data and run it again; do not edit the page.
"""


def argued():
    """The pools that all the cases share, with the case's matter shown as a word in brackets."""
    put = lambda t: t.replace("MATTER", "[the matter]").replace("JUDGE", "[the judge]").replace("BOOK", "[the book]")
    out = ["## What you argued from", "Each case has one line of each kind, always the same one. First what you did, told by you at the head of the verdict; then how a colleague begins when it has angered him."]
    for what, name in ARGUED.items():
        out.append(f"### {name[0].upper() + name[1:]}")
        out.append("\n".join(f"- *{word}:* " + " / ".join(put(x) for x in HOW[what, key]) for key, word in (("won", "He came over"), ("held", "He was unmoved"), ("soured", "He was angered"))))
        out.append("\n".join(f"- *Angered, {word}:* " + " / ".join(f"“{put(x)}”" for x in OPEN[what, key]) for key, word in (("even", "anybody"), ("hot", "hot"), ("soft", "soft"))))
    return out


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
        f"**What it would do:** {shown(n, f['would'])}",
        "**A colleague who agrees:**",
        "\n".join(f"- {say(x)}" for x in f["agrees"]),
        "**A colleague who objects:**",
        f"- {say(f['objects'][0])}\n- {say(f['objects'][1])} *(when both object)*",
        "**His reply:**",
        f"- *Won over:* {say(f['won'])}\n" + "\n".join(f"- *{label}{kind}:* {say(f[x + end])}" for label, x in (("Unmoved", "held"), ("Angered", "soured"))
                                                       for kind, end in (("", ""), (", hot", "_hot"), (", soft", "_soft"))),
        f"**The arrangement:** {shown(n, r['label'])}",
        f"{shown(n, r['tip'])}. Tests your {SKILL[r['skill']]}. Costs {PRICE[r['price']]}.",
        f"- *It works:* {shown(n, r['yes'])}\n- *It does not:* {shown(n, r['no'])}",
        "**The verdict:**",
        "\n".join(f"- *{label}:* {shown(n, x)}" for label, x in (
            ("The ruling", f"We ruled that {f['ruled']}."), ("What happened", f["outcome"]), (f"{shown(n, who)} accepts it", p["accept"]), ("They are reconciled", p["peace"]),
            ("Or you make a friend", p["more"]), ("If the grudge stays", p["grief"]))),
    ])


def text():
    out = [NOTE.strip()] + argued()
    for c in flow.flow_cases():
        n = c["n"]
        # Where the first screen has a form for each office a party may hold, the last is the one for no office.
        desc = c["desc"] if isinstance(c["desc"], str) else c["desc"][-1][1]
        out += [f"## {c['title']}", f"*Case {n}*", shown(n, desc), f"**The case again:** {shown(n, c['recall'])}", f"**The matter:** {shown(n, c['matter'])}"] + [answer(n, k, a) for k, a in enumerate(c["answers"], 1)]
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    DOC.write_text(text(), encoding="utf-8", newline="\n")
    print(DOC)
