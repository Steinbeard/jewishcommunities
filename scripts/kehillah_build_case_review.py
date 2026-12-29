"""Build docs/case-review/index.html: every Bet Din case as the game words it, for Daniel's review.

Reads the localization only; run it again after any change to the case writing. Published by
scripts/kehillah_build_wiki.py at /case-review/. The remarks are the editor's own (2026-12-21).
"""
import glob
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAH_A = {1, 2, 4}
LEAH_B = {102}
KEEP = {
    3: "Two different questions at once: the wife's food, or a rule for everybody.",
    4: "The law itself is what hurts here, and each answer costs somebody something.",
    7: "The price is a real dilemma, and the answer is still unknown when the court closes.",
    11: "Everybody can picture it, and the question of how much to recall is a real one.",
    13: "Small, and it turns on a detail.",
    14: "Nothing else in the docket is like it.",
    16: "Both sides are reasonable.",
    18: "It has to be settled tonight.",
    23: "The father and the mother each have a believable story.",
    32: "The stakes are clear and the count is not finished.",
    68: "The law is explained in one sentence, and the arrangement could be honest.",
    74: "The rule about the name of God makes an ordinary mistake serious.",
    100: "The question is who should judge, not who is right.",
    106: "\"No one has asked the child\" does more than the rest of the paragraph.",
    110: "The money has two good uses.",
}
FAMILY = {
    "A fund whose deed nobody has read": [18, 22, 46, 55, 75],
    "A grant or privilege nobody has read": [28, 39, 51, 54, 57],
    "A receipt or page that is missing": [20, 50, 52, 58, 76, 90, 101],
    "A thing someone must inspect": [62, 63, 64, 66, 67, 71, 72],
    "Can this witness be believed?": [79, 81, 85, 86, 93],
    "Is this judge fit to sit?": [80, 88, 95, 97],
    "Did the seller hide it, or the partner cheat?": [19, 24, 26, 38],
}
STRAW = {
    59: "Canceling every debt without asking the creditors is not a ruling a court would weigh.",
    88: "Canceling everything the three judges ever ruled is out of proportion to the complaint.",
    96: "Awarding the money because an interpreter is late is not a serious choice.",
    98: "Abolishing every court fee is out of proportion to one small debt.",
    105: "Punishing the accuser without hearing the witness is there only to be wrong.",
    108: "Canceling every sale of the expulsion answers a question nobody asked.",
    111: "Exempting every widow answers a question nobody asked.",
}
THIN = {
    43: "The title says a poor man's wedding, and the text is about a prominent family's.",
    59: "Two halves of a community and an old debt: there is no person to picture.",
    90: "A dispute about whether to swear, with no hint of what is at stake.",
    91: "Two rulings with smudged dates. It never says what the goods are, or why either side needs them.",
    92: "Hard to follow: who wrote the letter, and why does its bearer know what it says?",
    98: "It says the debt is small and nothing more, so there is little reason to care.",
}


def read_loc():
    loc = {}
    for name in glob.glob(str(ROOT / "localization/english/*.yml")):
        for m in re.finditer(r'(?m)^ ([\w.]+):\d* "(.*)"\s*$', Path(name).read_text(encoding="utf-8-sig")):
            loc[m[1]] = m[2]
    return loc


def words(text, n):
    a, b = ("Leah" if n in LEAH_A else "Reuven"), ("Leah" if n in LEAH_B else "Shimon")
    text = re.sub(r"\[kbd_litigant_a\.\w+\]", a, text)
    text = re.sub(r"\[kbd_litigant_b\.\w+\]", b, text)
    text = text.replace("[ROOT.Char.Custom('KehillahDinCastAScholar')]", "a scholar")
    text = text.replace("#T Source#!\\n", "")
    text = re.sub(r"#tooltip:\w+ #L (.*?)#!#!", r"\1", text)
    text = re.sub(r"\[\w+\|E\]", lambda m: m[0][1:-3], text)
    if re.search(r"\[|#|\$", text):
        raise ValueError(f"Case {n}: unread markup in {text!r}")
    paragraphs = [p for p in re.split(r"(?:\\n)+", text) if p.strip()]
    return "".join(f"<p>{html.escape(p.strip(), quote=False)}</p>" for p in paragraphs)


def cases(loc):
    events = {}
    for key in loc:
        m = re.match(r"kehillah_bet_din\.(\d+)1\.t$", key)
        if m and f"kehillah_bet_din.{m[1]}1.desc" in loc:
            events[loc[key]] = m[1]
    for n in range(1, 115):
        title = loc[f"kehillah_bet_din_case{n}_good_log_title"].removesuffix(": a sound ruling")
        event = events[title]
        parts = {k.split(".", 1)[1]: v for k, v in loc.items() if re.match(rf"kehillah_bet_din\.{event}\d\.", k)}
        yield n, title, event, parts


RESULT_LABELS = [
    ("outcome_1_great", "First answer, argued strongly"), ("outcome_2_unfunded", "Second answer, with no money"),
    ("ruling_1_advice", "First answer"), ("ruling_1_schedule", "First answer"), ("ruling_2_advice", "Second answer"),
    ("ruling_2_schedule", "Second answer"), ("ruling_3_advice", "Third answer"), ("ruling_3_schedule", "Third answer"),
    ("desc.pay", "First answer"), ("desc.cap", "Second answer"), ("desc.pledge", "Third answer"),
    ("outcome_1", "First answer"), ("outcome_2", "Second answer"), ("outcome_3", "Third answer"),
    ("quality_great", "Argued strongly"), ("quality_good", "Argued soundly"), ("quality_poor", "Argued weakly"),
]


def card(loc, n, title, event, parts):
    out, tags = [], []
    if n in KEEP:
        tags.append("keep")
    family = next((f for f, ns in FAMILY.items() if n in ns), None)
    if family:
        tags.append("alike")
    if n in STRAW or n in THIN:
        tags.append("weak")
    out.append(f'<article id="case-{n}" data-n="{n}" data-tags="{" ".join(tags)}"><h2><a href="#case-{n}">{n}</a> {html.escape(title, quote=False)}</h2>')
    out.append(f'<div class="open">{words(parts[event + "1.desc"], n)}</div>')
    out.append("<h3>The answers</h3><ol>")
    for letter in "abc":
        if event + "1." + letter in parts:
            out.append(f"<li>{words(parts[event + '1.' + letter], n)[3:-4]}</li>")
    out.append("</ol><h3>What the court records</h3><dl>")
    tails = {k.split(".", 1)[1]: v for k, v in parts.items()}
    for key, label in RESULT_LABELS:
        if key in tails:
            out.append(f"<dt>{label}</dt><dd>{words(tails[key], n)}</dd>")
    out.append("</dl>")
    # Case facts: the generic pair, or the older cases' own named pair.
    known = {k for k, _ in RESULT_LABELS} | {"t", "desc", "a", "b", "c", "fact_true_only", "fact_false_only"}
    facts = [v for k, v in tails.items() if k not in known and not k.endswith("tt") and not k.startswith("fact_")]
    facts += [tails[k] for k in ("fact_true", "fact_false") if k in tails]
    if facts:
        out.append("<h3>What the facts prove, one or the other</h3><ul>" + "".join(f"<li>{words(f, n)[3:-4]}</li>" for f in facts) + "</ul>")
    source = loc.get(f"kehillah_din_source_{n}_known") or loc.get(f"kehillah_din_source_{n}")
    out.append(f'<div class="src"><b>Source.</b> {words(source, n) if source else "<p>None recorded yet.</p>"}</div>')
    remarks = []
    if n in KEEP:
        remarks.append("One of the best. " + KEEP[n])
    if family:
        others = ", ".join(f'<a href="#case-{o}">{o}</a>' for o in FAMILY[family] if o != n)
        remarks.append(f"Looks like others: “{family}” ({others}).")
    if n in THIN:
        remarks.append("Thin. " + THIN[n])
    if n in STRAW:
        remarks.append("Weak third answer. " + STRAW[n])
    if remarks:
        out.append('<p class="remark"><b>Claude:</b> ' + " ".join(remarks) + "</p>")
    out.append('<div class="mark"><button data-v="keep">Keep</button><button data-v="rework">Rework</button><button data-v="cut">Cut</button>'
               f'<input type="text" aria-label="Note on case {n}" placeholder="Note"></div></article>')
    return "\n".join(out)


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Bet Din case review · Jewish Communities</title>
<style>
:root{--bg:#f7f3ea;--ink:#22201b;--mute:#6b6557;--line:#d9d0bd;--card:#fffdf7;--accent:#7a3b1d}
@media (prefers-color-scheme:dark){:root{--bg:#191713;--ink:#ece6d8;--mute:#a59d8c;--line:#3a352b;--card:#221f19;--accent:#e0a36f}}
*{box-sizing:border-box}
html{scroll-padding-top:120px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Georgia,"Iowan Old Style","Palatino Linotype",serif}
main{max-width:720px;margin:0 auto;padding:24px 16px 96px}
h1{font-size:1.8rem;line-height:1.2;margin:0 0 10px}
h2{font-size:1.25rem;line-height:1.3;margin:0 0 10px}
h2 a{display:inline-block;min-width:2em;color:var(--accent);text-decoration:none;font-variant-numeric:tabular-nums}
h3{font:600 14px/1.3 system-ui,sans-serif;color:var(--mute);margin:16px 0 4px}
p{margin:0 0 10px}a{color:var(--accent)}
ol,ul{margin:0;padding-left:24px}li{margin:3px 0}
dl{margin:0}dt{font:13px/1.4 system-ui,sans-serif;color:var(--mute);margin-top:6px}dd{margin:0}dd p{margin:0}
article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px;margin:16px 0}
.src{font-size:15px;margin-top:16px;padding-top:10px;border-top:1px solid var(--line);color:var(--mute)}.src p{display:inline}
.remark{font:14px/1.5 system-ui,sans-serif;margin:12px 0 0}
.mark{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
button,input{font:15px/1.2 system-ui,sans-serif;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:10px 12px;min-height:44px}
button[aria-pressed=true]{background:var(--accent);color:var(--bg);border-color:var(--accent)}
.mark input{flex:1 1 180px;min-width:0}
.bar{position:sticky;top:0;z-index:1;background:var(--bg);border-bottom:1px solid var(--line);padding:8px 0;display:flex;flex-wrap:wrap;gap:8px}
.bar input{flex:1 1 160px;min-width:0}
#count{font:14px/1.4 system-ui,sans-serif;color:var(--mute);margin:10px 0 0}
</style>
</head>
<body>
<main>
<h1>Bet Din cases, for review</h1>
<p>All 114 cases as the game words them on 21 December 2026. In play the names are real characters; Reuven, Shimon and Leah stand in for them here.</p>
<p>Mark a case Keep, Rework or Cut and add a note if you like. Marks stay on this device until you press <b>Copy my notes</b> and paste them into the chat.</p>
<h3>Claude's opinion</h3>
<p>Better, but not finished. Each case now states a dispute you can follow, and the padding is gone. What is left is sameness. From about case 15 nearly every case runs the same way: two people disagree, some missing fact would settle it, and the second answer is to go and find it out.</p>
<p>The numbers behind the choices are the same too. In 98 of the cases, looking into it never lowers the score, the third answer always does, and the first does if the facts turn out badly. So the player soon learns to pick the second answer without reading.</p>
<p>I would keep the best cases, merge or cut the look-alikes, and rewrite the rest so that looking into it has a price in the story, or cannot settle the question at all.</p>
<div class="bar"><input id="q" type="search" placeholder="Search or case number" aria-label="Search">
<button data-f="">All</button><button data-f="keep">Best</button><button data-f="alike">Look-alikes</button><button data-f="weak">Weakest</button><button id="copy">Copy my notes</button></div>
<p id="count"></p>
"""
TAIL = """<script>
const cards=[...document.querySelectorAll('article')],K='kehillah-case-review';let S={},F='';
try{S=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
const q=document.getElementById('q'),count=document.getElementById('count'),copy=document.getElementById('copy');
const save=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
function show(){const t=q.value.trim().toLowerCase();let c=0;for(const a of cards){
const hit=!t||(/^\\d+$/.test(t)?a.dataset.n===t:a.textContent.toLowerCase().includes(t));
const on=hit&&(!F||a.dataset.tags.split(' ').includes(F));a.hidden=!on;c+=on}
count.textContent=c+(c===1?' case':' cases');
document.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===F))}
for(const a of cards){const n=a.dataset.n,i=a.querySelector('input'),bs=a.querySelectorAll('.mark button');
const draw=()=>bs.forEach(b=>b.setAttribute('aria-pressed',(S[n]||{}).v===b.dataset.v));
i.value=(S[n]||{}).t||'';draw();
i.oninput=()=>{S[n]={...S[n],t:i.value};save()};
bs.forEach(b=>b.onclick=()=>{const o=S[n]||{};S[n]={...o,v:o.v===b.dataset.v?'':b.dataset.v};save();draw()})}
document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{F=b.dataset.f;show()});q.oninput=show;
copy.onclick=async()=>{const l=Object.keys(S).filter(n=>S[n].v||S[n].t).sort((a,b)=>a-b).map(n=>n+': '+[S[n].v,S[n].t].filter(Boolean).join(', '));
if(!l.length){copy.textContent='Nothing marked yet';}else{const t=l.join('\\n');try{await navigator.clipboard.writeText(t);copy.textContent='Copied '+l.length}catch(e){prompt('Copy this:',t)}}
setTimeout(()=>copy.textContent='Copy my notes',2000)};
document.querySelectorAll('a[href^="#case-"]').forEach(x=>x.addEventListener('click',()=>{F='';q.value='';show()}));
show();
</script>
</main>
</body>
</html>
"""


def main():
    loc = read_loc()
    body = [card(loc, *case) for case in cases(loc)]
    out = ROOT / "docs/case-review/index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(HEAD + "\n".join(body) + TAIL, encoding="utf-8", newline="\n")
    print(len(body), "cases ->", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
