"""Books written in play are objects (titles nobody holds), not numbered slots.

Run last, after any generator that writes rules or text for the catalogue's works:
    python scripts/kehillah_open_book.py
The catalogue keeps one placeholder work, work_authored_01, and the generators write rules for it as
for any other work. This turns those rules into rules about whichever book is in scope:kehillah_bk,
and writes the versions of shared templates (kehillah_..._book_effect) that take a book instead of a
work's name. Running it again changes nothing; --check only says whether anything would. docs/implementation/2026-12-24-books-as-objects.md
"""
from __future__ import annotations
import collections, json, re, sys, zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from kehillah_open_book_first import First, names
TOK = re.compile(r'(?P<ws>[\s]+)|(?P<com>#[^\n]*)|(?P<str>"(?:[^"\\]|\\.)*")|(?P<op>\?=|>=|<=|!=|==|=|<|>)|(?P<ob>\{)|(?P<cb>\})|(?P<w>[^\s#"{}=<>?!]+(?:\?(?!=)[^\s#"{}=<>?!]*)*|[?!])')
class N:
    """A statement: key op value, a bare value, or a block. s/e are its span in the text."""
    __slots__ = ("key", "op", "val", "kids", "s", "e", "bs", "be", "up")
    def __init__(self, key, op, val, kids, s, e, bs=None, be=None):
        self.key, self.op, self.val, self.kids, self.s, self.e, self.bs, self.be, self.up = key, op, val, kids, s, e, bs, be, None
        for k in kids or (): k.up = self
    def text(self, t): return t[self.s:self.e]
    def walk(self):
        yield self
        for k in self.kids or (): yield from k.walk()
def parse(t: str) -> N:
    toks = [(m.lastgroup, m.group(), m.start(), m.end()) for m in TOK.finditer(t) if m.lastgroup not in ("ws", "com")]
    i = 0
    def block(end):
        nonlocal i
        kids = []
        while i < len(toks):
            k, x, s, e = toks[i]
            if k == "cb":
                assert end, ("stray }", t.count("\n", 0, s) + 1)
                return kids
            if k == "ob":
                i += 1; ks = block(True); ce = toks[i][3]; kids.append(N(None, None, None, ks, s, ce, e, toks[i][2])); i += 1; continue
            assert k in ("w", "str"), (k, x, t.count("\n", 0, s) + 1)
            i += 1
            if i < len(toks) and toks[i][0] == "op":
                op = toks[i][1]; i += 1; k2, x2, s2, e2 = toks[i]
                if k2 == "ob":
                    i += 1; ks = block(True); ce = toks[i][3]; kids.append(N(x, op, None, ks, s, ce, e2, toks[i][2])); i += 1
                else:
                    i += 1
                    if i < len(toks) and toks[i][0] == "ob" and x2 in ("hsv", "rgb", "scripted_trigger", "scripted_effect", "list"):
                        i += 1; ks = block(True); ce = toks[i][3]; kids.append(N(x, op, x2, ks, s, ce, toks[i][2], toks[i][2])); i += 1
                    else: kids.append(N(x, op, x2, None, s, e2))
            else: kids.append(N(x, None, None, None, s, e))
        assert not end, "missing }"
        return kids
    return N(None, None, None, block(False), 0, len(t), 0, len(t))
SLOT = re.compile(r"authored[_.](\d\d\d?)\b|authored_(\d\d\d?)(?=_)|KEHILLAH_AUTHORED_TITLE_(\d\d\d?)_|KehillahAuthored(?:Kind|Title|Lang)(\d\d\d?)")
def slots(x: str) -> set[int]: return {int(next(g for g in m if g)) for m in SLOT.findall(x)}

# ---- The open book. The generators write their rules for one placeholder slot; this turns them into
# rules about whatever book object is in scope:kehillah_bk. The open key is "-", which is what the
# interface reads as the flag name of anything that is not a flag.
P = "work_authored_01"
P_ID = "44"  # the placeholder's number in kehillah_study_current_work_id
BK = "scope:kehillah_bk"
LIST = "kehillah_books"
# A course, a card or an offer is remembered by number; for a written book the variable beside it holds the book.
BESIDE = {"kehillah_study_current_work_id": "kehillah_study_current_work", "kehillah_study_pending_work_id": "kehillah_study_pending_work",
          "kehillah_visit_home_work_id": "kehillah_visit_home_work", "kehillah_study_teacher_previous_id": "kehillah_study_teacher_previous_work",
          "kehillah_study_teacher_next_id": "kehillah_study_teacher_next_work", "kehillah_study_guidance_book_id": "kehillah_study_guidance_book",
          "kehillah_lib_holders_work_id": "kehillah_lib_holders_work", "kehillah_lib_readers_work_id": "kehillah_lib_readers_work",
          **{f"kehillah_study_offer_{n}": f"kehillah_study_offer_{n}_work" for n in ("1", "2", "3", "$GENRE$")}}
IDS = "|".join(re.escape(k) for k in sorted(BESIDE, key=len, reverse=True))
IDTEST = re.compile(r"(?:%s)\s*\??=\s*%s\b" % (IDS, P_ID)); IDSET = re.compile(r"name\s*=\s*(%s)\s+value\s*=\s*%s\b" % (IDS, P_ID)); START = re.compile(r"\bWORK_ID\s*=\s*%s\b" % P_ID)
def settled(x):
    """The placeholder's number, once its rule knows the book, is written by name: that is also how a second run knows the rule is done."""
    for q in (IDTEST, IDSET, START): x = q.sub(lambda m: re.sub(P_ID + "$", "kehillah_book_work_id", m[0]), x)
    return AS_VALUE.sub(r"scope:kehillah_bk = { save_scope_as = \1 }", x)
AS_VALUE = re.compile(r"save_scope_value_as = \{ name = (\S+) value = scope:kehillah_bk \}")  # a flag is a value; a book is not
def about(x): return P in x or "authored.01" in x or "authored_01_tt" in x or bool(IDTEST.search(x) or IDSET.search(x) or START.search(x))
TRIG = {"limit", "trigger", "is_shown", "is_valid", "is_valid_showing_failures_only", "potential", "allow", "modifier", "can_pick", "is_available",
        "filter", "alternative_limit", "trigger_if", "trigger_else_if", "trigger_else"}
MATH = {"value", "add", "subtract", "multiply", "divide", "min", "max", "days", "weeks", "months", "years", "order_by", "weight", "chance", "change"}
VAR_OPS = {"set_variable", "change_variable", "clamp_variable", "remove_variable", "has_variable"}
GV_OPS = {"set_global_variable", "change_global_variable", "clamp_global_variable", "remove_global_variable", "has_global_variable"}
NOSCOPE = {"kehillah_din_seder_migrate_effect", "kehillah_din_topic_migrate_effect", "kehillah_homiletics_migrate_effect", "kehillah_lib_card_flags_effect",
           "kehillah_language_refresh_all_prestige_effect", "kehillah_review_yearly_unread_effect"}
CHAIN = {"else_if", "else", "trigger_else_if", "trigger_else"}
SIMPLE = re.compile(r"-?[\d.]+$|(yes|no)$|flag:|scope:|local_var:")

def indent(x, by="\t"): return "\n".join(by + l if l.strip() else l for l in x.split("\n"))
OTHER = re.compile(r"\bwork_(?!authored_01|id\b|unit|book)[a-z]|(?<=_)work_(?!authored_01|id\b)(?:tanakh|bavli|mishnah|targum|sefer|rif|rashi|mekhilta)")
def base_name(name): return re.sub(r"_+", "_", name.replace(P, "")).strip("_")

class Conv:
    def __init__(self, defs, loc, rebinders=()):
        self.ctx, self.ctype, self.top = None, "character", None
        self.rebinders, self.stash, self.wrapped = set(rebinders), collections.Counter(), set()
        self.defs, self.loc = defs, loc      # name -> (kind, text of body, file); loc keys that name P
        self.twins, self.maps, self.notes, self.locref = {}, set(), [], {}
    def note(self, what, x): self.notes.append((what, getattr(self, "file", "?"), x[:400]))

    # -- words
    def word(self, x, key=None):
        if not about(x): return x
        q = x.startswith('"'); y = x.strip('"')
        if y == "flag:" + P: return BK
        if y == P: self.note("bare key", f"{key} = {x}"); return "-"
        if re.fullmatch(r"flag:%s_(?:1|\$N\$)" % P, y): return BK  # its one way of reading: the study window reads it off the book
        if y in self.loc:
            if self.ctx: self.locref.setdefault(y, set()).add(self.ctx); return y.replace(P, "-in_" + self.ctx[0]).replace("authored.authored_01", "authored.-in_" + self.ctx[0])
            self.locref.setdefault(y, set()).add(None); r = y.replace(P, "-bk").replace("authored.authored_01", "authored.-bk"); return f'"{r}"' if q else r
        m = re.search(r"global_var:kehillah_wk_%s_([\w$]+)" % P, y)
        if m: y = y[:m.start()] + BK + ".var:kehillah_bk_" + m[1] + y[m.end():]
        m = re.search(r"(?<![\w])var:(\w*%s\w*)" % P, y)
        if m:
            b = base_name(m[1]); self.maps.add(b)
            if y[m.end():]: self.note("map read with a tail", y)
            return f'"{y[:m.start()]}variable_map({b}|{BK}){y[m.end():]}"'
        if "flag:" in y and P in y: self.note("flag built from the key", y)
        y = y.replace(P, "-"); return f'"{y}"' if q else y

    # -- statements about the book in scope
    def bound(self, n, t, mode):
        r = self.bound_(n, t, mode)
        if n.key and n.key in self.rebinders and mode in ("effect", "trigger"):
            self.stash[self.file] += 1; w = f"kehillah_bk_{zlib.crc32(self.file.encode()) % 100000}_{self.stash[self.file]}"
            r = f"{BK} = {{ save_temporary_scope_as = {w} }} {r.replace(BK, 'scope:' + w)} scope:{w} = {{ save_temporary_scope_as = kehillah_bk }}"; self.wrapped.add((n.key, mode))
        return r
    def bound_(self, n, t, mode):
        x = n.text(t)
        if not about(x): return x
        k = n.key
        if k == "set_variable" and n.kids and IDSET.search(x): m = IDSET.search(x)[1]; return f"{x} set_variable = {{ name = {BESIDE[m]} value = {BK} }}"
        if n.kids and any(c.key == "WORK_ID" and c.val == P_ID for c in n.kids):
            return f"set_variable = {{ name = kehillah_study_current_work value = {BK} }} " + self.splice(n, t, lambda c: self.bound(c, t, mode))
        if k == "WORK_ID": return x
        if self.idtest(n): return self.pair(n, f"{self.beside(n)} ?= {BK}")
        if (n.op in ("=", "?=") and n.val == "flag:" + P and k and not re.fullmatch(r"[a-z_]+|[A-Z_]+", k)) or (k == "this" and n.val == "flag:" + P):
            return f"{self.word(k)} {n.op} {BK}"
        if k in GV_OPS | VAR_OPS:
            r = self.varop(n, t, mode)
            if r is not None: return r
        if k == "exists" and n.val:
            m = re.fullmatch(r"(?:(.*)\.)?var:(\w*%s\w*)" % P, n.val)
            if m:
                b = base_name(m[2]); self.maps.add(b); r = f"is_key_in_variable_map = {{ name = {b} target = {BK} }}"
                return f"{m[1]} = {{ {r} }}" if m[1] else r
        if n.kids is None: 
            if k is not None and n.op: return f"{self.word(k)} {n.op} {self.word(n.val, k)}"
            return self.word(k)
        par = {c.key: c for c in n.kids if c.op == "=" and c.val is not None and c.key and re.fullmatch(r"[A-Z][A-Z_0-9]*", c.key)}
        if k in self.defs and par and any(c.val == P for c in par.values()):
            keys = tuple(sorted(a for a, c in par.items() if c.val == P)); tw = self.twin(k, keys)
            rest = " ".join(f"{a} = {self.word(c.val, a)}" for a, c in par.items() if c.val != P)
            return f"{tw} = {{ {rest} }}" if rest else f"{tw} = yes"
        if k and "$" in k and any(c.val == P for c in par.values()):  # the name of the rule is a parameter itself
            keys = tuple(sorted(a for a, c in par.items() if c.val == P)); like = re.compile(re.sub(r"\\\$\w+\\\$", r"\\w+", re.escape(k)))
            some = [d for d in self.defs if like.fullmatch(d) and self.defs[d][1].count(f"${keys[0]}$")]; assert some, k
            for d in some: self.twin(d, keys)
            assert len(par) == len(keys), x; return re.sub(r"_(effect|trigger)$", r"_book_\1", k) + " = yes"
        return self.splice(n, t, lambda c: self.bound(c, t, self.sub(c, mode)))
    def splice(self, n, t, f):
        out, at = [], n.bs if n.bs is not None else n.s
        head = t[n.s:at] if n.key is not None else ""
        if P in head: head = self.word(n.key) + head[len(n.key):]
        elif n.key is None and n.bs: head = t[n.s:n.bs]
        for c in n.kids: out.append(t[at:c.s]); out.append(f(c)); at = c.e
        return head + "".join(out) + t[at:n.e]
    def sub(self, c, mode):
        if c.kids is None: return mode
        if mode == "trigger": return "value" if c.key in MATH and any(a.key in ("value", "add") for a in c.kids) else mode
        if c.key in TRIG: return "trigger"
        if c.key in MATH and mode == "effect" and any(a.key in ("value", "add", "if") for a in c.kids): return "value"
        return mode
    def varop(self, n, t, mode):
        glob = n.key in GV_OPS; op = n.key.replace("global_", "").replace("_variable", "")
        name = n.val if n.kids is None else next(c.val for c in n.kids if c.key == "name")
        if P not in name:  # only the value speaks of the book
            return None
        if glob:
            m = re.fullmatch(r"kehillah_wk_%s_([\w$]+)" % P, name)
            if not m: self.note("global variable outside kehillah_wk_", name); return None
            f = "kehillah_bk_" + m[1]
            if op == "has": return f"{BK} = {{ has_variable = {f} }}"
            if op == "remove": return f"{BK} = {{ remove_variable = {f} }}"
            if n.kids is None: return f"{BK} = {{ set_variable = {f} }}"
        else:
            f = base_name(name); self.maps.add(f)
            if op == "has": return f"is_key_in_variable_map = {{ name = {f} target = {BK} }}"
            if op == "remove": return f"remove_from_variable_map = {{ name = {f} key = {BK} }}"
            if n.kids is None: return f"add_to_variable_map = {{ name = {f} key = {BK} value = yes }}"
        rest = [c for c in n.kids if c.key != "name"]
        if op == "set":
            v = next(c for c in rest if c.key == "value"); tail = " ".join(c.text(t) for c in rest if c is not v)
            vt = self.word(v.val, "value") if v.kids is None else self.bound(v, t, "value").split("=", 1)[1].strip()
            pre = ""
            if not (v.kids is None and SIMPLE.match(vt)): pre = f"set_local_variable = {{ name = kehillah_bk_new value = {vt} }} "; vt = "local_var:kehillah_bk_new"
            tail = (" " + tail) if tail else ""
            if glob: return pre + f"{BK} = {{ set_variable = {{ name = {f} value = {vt}{tail} }} }}"
            return pre + f"add_to_variable_map = {{ name = {f} key = {BK} value = {vt}{tail} }}"
        # change / clamp: through a local variable
        body = " ".join(self.bound(c, t, "value") for c in rest)
        read = f"{BK}.var:{f}" if glob else f'"variable_map({f}|{BK})"'
        have = f"{BK} = {{ has_variable = {f} }}" if glob else f"is_key_in_variable_map = {{ name = {f} target = {BK} }}"
        put = f"{BK} = {{ set_variable = {{ name = {f} value = local_var:kehillah_bk_new }} }}" if glob else f"add_to_variable_map = {{ name = {f} key = {BK} value = local_var:kehillah_bk_new }}"
        return f"if = {{ limit = {{ {have} }} set_local_variable = {{ name = kehillah_bk_new value = {read} }} {op}_local_variable = {{ name = kehillah_bk_new {body} }} {put} }}"

    # -- twins of the shared templates
    def twin(self, k, keys):
        kind = "trigger" if k.endswith("_trigger") else "effect"
        nm = re.sub(r"_(effect|trigger)$", "", k) + "_book_" + kind
        if (k, keys) not in self.twins:
            self.twins[(k, keys)] = None
            body = re.sub(r"(?m)^[ \t]*#.*\$(?:%s)\$.*\n" % "|".join(keys), "", self.defs[k][1])  # its comments speak of a name
            for who in set(re.findall(r"(\S+) \??= flag:\$(?:%s)\$" % "|".join(keys), body)): body = body.replace(f"NOT = {{ kehillah_is_book_trigger = {{ BOOK = {who} }} }} ", "")  # here it may be one
            body = re.sub(r"NOT = \{ AND = \{ (\S+ \??= flag:\$\w+\$) \} \}", r"NOT = { \1 }", body)
            for a in keys: body = body.replace(f"${a}$", P)
            r = parse(body); keep = getattr(self, "file", None); self.file = f"twin of {k}"
            self.twins[(k, keys)] = (nm, kind, "".join(self.splice_root(r, body, lambda c: self.bound(c, body, self.sub(c, kind))))); self.file = keep
        return nm
    def splice_root(self, r, t, f):
        out, at = [], 0
        for c in r.kids: out.append(t[at:c.s]); out.append(f(c)); at = c.e
        out.append(t[at:]); return out

    # -- finding the book
    def idtest(self, n): return n.op in ("=", "?=") and n.val == P_ID and n.key and re.search(r"(?:^|[.:])(%s)$" % IDS, n.key)
    def beside(self, n): m = self.idtest(n); return n.key[:m.start(1)] + BESIDE[m[1]]
    def has(self, n, t): return about(n.text(t))
    def tests(self, n, t):
        """The statement in this limit that says which book it is, however deep in plain scopes and ANDs."""
        for c in n.kids or ():
            if self.idtest(c): return c
            if c.op in ("=", "?=") and c.val == "flag:" + P and c.key not in ("target", "value"): return c
            if c.kids and c.key not in ("OR", "NOT", "NOR", "NAND") and not re.match(r"any_|trigger_if", c.key or "") and self.has(c, t):
                r = self.tests(c, t)
                if r: return r
        return None
    def dispatch(self, n, t):
        if self.idtest(n) or (n.op in ("=", "?=") and n.val == "flag:" + P and n.key not in ("target", "value")): return n
        if n.key in ("if", "else_if", "trigger_if", "trigger_else_if"): return next((self.tests(c, t) for c in n.kids if c.key == "limit"), None)
        if n.key == "text": return next((self.tests(c, t) for c in n.kids if c.key == "trigger"), None)
        if n.key == "AND" or (n.op and n.kids and re.match(r"(scope:|var:|root|involved_activity)", n.key or "")): return self.tests(n, t)
        return None
    def covered(self, n, t):
        """Every mention of the book inside n sits under a test of its own."""
        return n.kids is not None and all(self.dispatch(c, t) or self.covered(c, t) for c in n.kids if self.has(c, t)) and P not in (n.key or "")
    def mixed(self, n, t):
        """Other works are listed beside this one inside n, so the loop belongs further in."""
        if not n.kids or not OTHER.search(n.text(t)): return False
        return not any(c.key in ("limit", "trigger") and self.has(c, t) and not OTHER.search(c.text(t)) for c in n.kids)
    def pair(self, n, test):
        """The number says it is a written book; the variable beside it, which."""
        both = f"{n.key} {n.op} {n.val} {test}"; return f"AND = {{ {both} }}" if n.up is not None and n.up.key in ("OR", "NOR", "NOT", "NAND") else both
    def binder(self, d, bind=True):
        x = self.beside(d) if self.idtest(d) else d.key
        r = f"kehillah_{'bind_book' if bind else 'is_book'}_trigger = {{ BOOK = {x} }}"
        return self.pair(d, r) if self.idtest(d) else r
    def path(self, n, d):
        """How text reads the variable that names the book, from the character the text is asked of."""
        x = self.beside(d) if self.idtest(d) else d.key; at = []; u = d.up
        while u is not None and u is not n: at.insert(0, u.key); u = u.up
        at = [k for k in at if k and k not in ("trigger", "limit", "AND")]; at += x.split("."); e = {"character": "ROOT.Char", "artifact": "ROOT.Artifact"}[self.ctype]
        for k in at[:-1]: e += {"involved_activity": ".GetInvolvedActivity", "primary_title": ".GetPrimaryTitle"}[k]
        v = at[-1].split(":", 1)[1]; return v, f"{e}.MakeScope.Var('{v}')"
    def named(self, n, t, mode, d):
        if mode == "cloc" or n.key == "text":
            self.ctx = self.path(n, d); r = self.bound_with(n, t, "cloc", d, self.binder(d, False)); self.ctx = None; return r
        r = self.bound_with(n, t, mode, d, self.binder(d, mode != "cloc")); return r
    def bound_with(self, n, t, mode, d, b):
        if n is d: return b
        if n.kids is None or not (n.s <= d.s and d.e <= n.e): return self.bound(n, t, mode)
        # the test goes first in its block, so that everything after it is about this book
        kids = n.kids
        if d in kids and kids[0] is not d and all(self.has(c, t) for c in kids[:kids.index(d)]): self.note("book named after it is used", n.text(t))
        return self.splice(n, t, lambda c: self.bound_with(c, t, self.sub(c, mode), d, b))
    def free(self, n, t, mode):
        """A block with no book in scope."""
        out, at, i = [], n.bs if n.bs is not None else 0, 0
        out.append(t[n.s:at] if n.bs is not None else "")
        kids = n.kids
        while i < len(kids):
            c = kids[i]
            if not self.has(c, t): i += 1; continue
            out.append(t[at:c.s]); at = c.e; m = self.sub(c, mode); d = self.dispatch(c, t)
            if d: out.append(self.named(c, t, m, d)); i += 1; continue
            if self.covered(c, t) or self.mixed(c, t): out.append(self.free(c, t, m)); i += 1; continue
            run = [c]
            while mode != "trigger" and i + 1 < len(kids) and self.has(kids[i + 1], t) and not self.dispatch(kids[i + 1], t) and not self.covered(kids[i + 1], t) and not self.mixed(kids[i + 1], t) and kids[i + 1].key not in CHAIN | {"if"} and c.key not in CHAIN | {"if"}:
                i += 1; run.append(kids[i])
            nxt = kids[i + 1].key if i + 1 < len(kids) else None
            out.append(self.loop(n, run, t, mode, nxt)); at = run[-1].e; i += 1
        out.append(t[at:n.e]); return "".join(out)
    def loop(self, n, run, t, mode, nxt):
        c = run[0]; ls = t.rfind("\n", 0, c.s) + 1; ind = re.match(r"\s*", t[ls:])[0].split("\n")[-1] if not t[ls:c.s].strip() else ""
        if n.key == "random_list" and mode != "cloc": return self.pick(c, t, ind)
        if mode == "cloc": self.note("BY HAND " + mode, c.text(t)); return c.text(t)
        m = self.sub(c, mode)
        if mode == "trigger":
            up = n.key or ""
            if up not in ("OR", "NOR", "NOT", "any_false"): self.note("BY HAND conjunction", (n.up.key or "") + " / " + up + " / " + c.text(t))
            return f"any_in_global_list = {{ variable = {LIST} save_temporary_scope_as = kehillah_bk prev = {{ {self.bound(c, t, m)} }} }}"
        if c.key in CHAIN or nxt in CHAIN:
            lim = next((a for a in c.kids if a.key == "limit"), None)
            if not lim or not self.has(lim, t): self.note("BY HAND chain", c.text(t)); return c.text(t)
            new = f"limit = {{ any_in_global_list = {{ variable = {LIST} save_temporary_scope_as = kehillah_bk prev = {{ {' '.join(self.bound(a, t, 'trigger') for a in lim.kids)} }} }} }}"
            return self.splice(c, t, lambda a: new if a is lim else self.bound(a, t, self.sub(a, mode)))
        body = "\n".join((ind if k else "") + self.bound(a, t, self.sub(a, mode)) for k, a in enumerate(run))
        if self.top in NOSCOPE:  # run by the calendar, from nobody
            body = body.replace("\n" + ind, "\n" + ind + "\t"); return f"every_in_global_list = {{\n{ind}\tvariable = {LIST}\n{ind}\tsave_temporary_scope_as = kehillah_bk\n{ind}\t{body}\n{ind}}}"
        body = body.replace("\n" + ind, "\n" + ind + "\t\t")
        return f"every_in_global_list = {{\n{ind}\tvariable = {LIST}\n{ind}\tsave_temporary_scope_as = kehillah_bk\n{ind}\tprev = {{\n{ind}\t\t{body}\n{ind}\t}}\n{ind}}}"
    def pick(self, c, t, ind):
        """A branch of a random_list for one book: as likely as a branch for each of them."""
        trig = [a for a in c.kids if a.key == "trigger"]; rest = [a for a in c.kids if a.key != "trigger"]; assert len(trig) == 1 and not any(a.key == "modifier" for a in rest), c.text(t)
        conds = " ".join(self.bound(a, t, "trigger") for a in trig[0].kids); body = ("\n" + ind + "\t\t\t").join(self.bound(a, t, self.sub(a, "effect")) for a in rest)
        lim = f"variable = {LIST} limit = {{ save_temporary_scope_as = kehillah_bk prev = {{ {conds} }} }}"; i = "\n" + ind
        return (f"{c.key} = {{{i}\ttrigger = {{ any_in_global_list = {{ variable = {LIST} save_temporary_scope_as = kehillah_bk prev = {{ {conds} }} }} }}"
                f"{i}\tmodifier = {{ add = {{ value = -{c.key} every_in_global_list = {{ {lim} add = {c.key} }} }} }}"
                f"{i}\trandom_in_global_list = {{{i}\t\t{lim}{i}\t\tsave_temporary_scope_as = kehillah_bk{i}\t\tprev = {{{i}\t\t\t{body}{i}\t\t}}{i}\t}}{i}}}")
    def file_text(self, t, mode, file):
        self.file = file; r = parse(t); out, at = [], 0
        for c in r.kids:
            if not self.has(c, t): continue
            out.append(t[at:c.s]); at = c.e
            if c.key and P in c.key: out.append(self.bound(c, t, mode))
            else:
                self.top = c.key; self.ctype = next((a.val for a in c.kids or () if a.key == "type"), "character") if mode == "cloc" else "character"
                out.append(self.free(c, t, mode) if c.kids is not None else self.bound(c, t, mode))
        out.append(t[at:]); return "".join(out)

# ---- Text. "-" in a key: the book is the row's own Scope. "-bk": the book is in kehillah_bk (an effect's
# tooltip). "-in_X": the book is what the variable X names, for customizable localization.
ASK = "GuiScope.SetRoot({root}).AddScope('kehillah_bk', {book}).ScriptValue("
class Text:
    def __init__(self, lines): self.L, self.done, self.langs = lines, {}, {}
    @staticmethod
    def ctx(which):
        if which == "row": return "-", "Scope.Title"
        if which is None: return "-bk", "kehillah_bk"
        return "-in_" + which[0], which[1] + ".Title"
    def variant(self, key, suf): return key.replace("authored.authored_01", "authored." + suf).replace(P, suf)
    def want(self, key, which):
        suf, title = self.ctx(which); new = self.variant(key, suf)
        if key not in self.L: assert new in self.L, f"no text {key}: run the generator that writes it"; return new
        if new not in self.done: self.done[new] = None; self.done[new] = self.text(self.L[key], which)
        return new
    def text(self, x, which):
        if x == P: return "-"
        suf, title = self.ctx(which); at = title + ".MakeScope"
        if x == "$KEHILLAH_SEFARIM_PLACE_WRITTEN_IN_PLAY$":  # a book knows where it was written
            x = f"[Select_CString({at}.Var('kehillah_bk_place').IsSet, {at}.Var('kehillah_bk_place').Title.GetNameNoTier, Localize('KEHILLAH_SEFARIM_PLACE_WRITTEN_IN_PLAY'))]"
        x = re.sub(r"\[GetPlayer\.Custom\('KehillahAuthoredTitle01'\)\]", f"[{title}.GetNameNoTierNoTooltip]", x)
        x = x.replace("A [GetPlayer.Custom('KehillahAuthoredKind01')|l]", f"[{title}.Custom('KehillahBookMatter')|U]")  # "A chronicle of Worms"
        x = x.replace("GetPlayer.Custom('KehillahAuthoredKind01')", f"{title}.Custom('KehillahBookKind')")
        if "KehillahAuthoredLang01" in x: self.langs[suf] = at
        x = x.replace("GetPlayer.Custom('KehillahAuthoredLang01')", f"Localize(Concatenate(Concatenate('kehillah_bk_lang_', {at}.Var('kehillah_bk_lang').GetFlagName), '_{suf}'))")
        x = re.sub(r"GetGlobalVariable\('kehillah_wk_%s_(\w+)'\)" % P, lambda m: f"{at}.Var('kehillah_bk_{m[1]}')", x)
        def ask(m):
            root = {"GetPlayer.MakeScope.Var('kehillah_ledger_rite')": "GetPlayer.MakeScope.Var('kehillah_ledger_rite').Rite.MakeScope"}.get(m[1], m[1])
            return ASK.format(root=root, book=at) + f"'{m[2].replace(P, '-')}')"
        x = re.sub(r"(GetPlayer\.MakeScope(?:\.Var\('kehillah_ledger_rite'\))?)\.ScriptValue\('(\w*%s\w*)'\)" % P, ask, x)
        x = re.sub(r"#tooltip:(\w*%s\w*)" % P, lambda m: "#tooltip:" + self.want(m[1], (which[0] + "-tip", which[1].replace("ROOT.Char", "GetPlayer")) if isinstance(which, tuple) else which), x)
        x = re.sub(r"\$([\w.]*(?:%s|authored_01)[\w.]*)\$" % P, lambda m: f"${self.want(m[1], which)}$", x)
        assert P not in x, x
        return x

# ---- Running it.
ROOT = Path(__file__).resolve().parents[1]
CHECK, CHANGED = "--check" in sys.argv, []
MANIFEST = ROOT / "scripts/kehillah_open_book.json"  # the templates that have a version for books, and where text finds a book
TWINS = {"effect": ROOT / "common/scripted_effects/kehillah_open_book_generated_effects.txt", "trigger": ROOT / "common/scripted_triggers/kehillah_open_book_generated_triggers.txt"}
ROOTS = [["kehillah_sefer_write_authored_work_effect", ["SLOT"]]]  # called for a book only by hand-written rules
SKIP = {"kehillah_books_from_slots_generated_effects.txt"}
def read(p):
    b = p.read_bytes(); t = b.decode("utf-8-sig"); return t.replace("\r\n", "\n"), b.startswith(b"\xef\xbb\xbf"), "\r\n" in t
def write(p, t, bom=True, crlf=False):
    b = (b"\xef\xbb\xbf" if bom else b"") + (t.replace("\n", "\r\n") if crlf else t).encode()
    if not p.exists() or p.read_bytes().replace(b"\r\n", b"\n") != b.replace(b"\r\n", b"\n"):  # Git may have changed the line endings
        CHANGED.append(p.relative_to(ROOT).as_posix()); print("would change" if CHECK else "wrote", CHANGED[-1])
        if not CHECK: p.write_bytes(b)
def kind(rel): return "value" if "script_values/" in rel else "trigger" if "scripted_triggers/" in rel else "cloc" if "customizable" in rel else "effect"
LINE = re.compile(r" ([\w.\-]+):\d* ?\"(.*)\"")
def own_lists(x):
    """A list kept under the work's name (who approved it, who banned it) is kept on the book."""
    for n in sorted((n for n in parse(x).walk() if n.key == "every_in_global_list" and n.kids[0].val.startswith("kehillah_wk_-_")), key=lambda n: -n.s):
        old = n.kids[0].val; b = x[n.bs:n.be].replace(old, old.replace("kehillah_wk_-_", "kehillah_bk_"), 1)
        x = x[:n.s] + f"scope:kehillah_bk = {{ every_in_list = {{{b}}} }}" + x[n.e:]
    x = re.sub(r"add_to_global_variable_list = \{ name = kehillah_wk_-_(\w+) target = this \}", r"save_temporary_scope_as = kehillah_bk_judge scope:kehillah_bk = { add_to_variable_list = { name = kehillah_bk_\1 target = scope:kehillah_bk_judge } }", x)
    assert "kehillah_wk_-_" not in x, x
    return x
def script(manifest):
    files, defs = {}, {}
    for p in sorted([*(ROOT / "common").rglob("*.txt"), *(ROOT / "events").rglob("*.txt")]):
        if p.name in SKIP or p in TWINS.values(): continue
        rel = p.relative_to(ROOT).as_posix(); files[rel] = (p, *read(p))
        if "scripted_effects/" in rel or "scripted_triggers/" in rel:
            t = files[rel][1]
            for k in parse(t).kids:
                if k.kids is not None: defs[k.key] = ("t" if "triggers/" in rel else "e", t[k.bs:k.be], rel)
    loc = {m[1] for p in (ROOT / "localization/english").rglob("*.yml") for m in re.finditer(r"^ ([\w.\-]*(?:work_authored_01|authored\.authored_01)[\w.\-]*):", read(p)[0], re.M)}
    # Text already done has no placeholder line left; its row version ("-") says there was one.
    loc |= {m[1].replace("authored.-", "authored.authored_01").replace("-", P) for p in (ROOT / "localization/english").rglob("*.yml") for m in re.finditer(r"^ ([\w.]*-(?:[_.][\w.]*)?):", read(p)[0], re.M)}
    todo = {rel: v for rel, v in files.items() if about(v[1])}
    def run(rebinders):
        c = Conv(defs, loc, rebinders); out = {rel: c.file_text(t, kind(rel), rel) for rel, (p, t, *_) in todo.items()}
        for k, keys in manifest["templates"] + ROOTS:
            if k in defs: c.twin(k, tuple(keys))
        return c, out
    c, out = run(())
    # Which rules look at other books, themselves or through what they call: the book in hand is put back after them.
    body = {}
    for rel, (p, t, *_) in files.items():
        if "scripted_" in rel and ("effects/" in rel or "triggers/" in rel):
            x = out.get(rel, t); body.update({k.key: x[k.s:k.e] for k in parse(x).kids if k.kids is not None})
    body.update({nm: x for nm, _, x in c.twins.values()})
    looks = {k for k, x in body.items() if "save_temporary_scope_as = kehillah_bk" in x or "kehillah_bind_book_trigger" in x}
    words = {k: set(re.findall(r"kehillah_[\w-]+(?= = (?:\{|yes|no))", x)) for k, x in body.items()}
    while more := {k for k, w in words.items() if k not in looks and w & looks}: looks |= more
    looks |= {k for (k, _), (nm, *_) in c.twins.items() if nm in looks}
    c, out = run(looks)
    for what, rel, x in c.notes: print("LOOK AT", what, "|", rel, "|", re.sub(r"\s+", " ", x)[:200])
    assert not c.notes, "the converter met something it has no rule for"
    done = {rel: settled(out[rel]) if rel in out else v[1] for rel, v in files.items() if rel != OWN}; twins = {}
    for k, p in TWINS.items():
        rows = [f"# GENERATED by scripts/kehillah_open_book.py from the rules of the same name without _book_.", "# scope:kehillah_bk is the book.", ""]
        for (name, keys), (nm, kd, x) in sorted(c.twins.items()):
            if kd == k: rows.append(f"{nm} = {{{own_lists(settled(x))}}}")
        twins[p.relative_to(ROOT).as_posix()] = "\n".join(rows) + "\n"
    done.update(twins); manifest["holders"] = sorted(names(done.values()))
    rels = sorted((r for r, x in done.items() if MIXED.search(x)), key=lambda r: -len(done[r]))
    with ProcessPoolExecutor(4) as pool: done.update(zip(rels, pool.map(first, [done[r] for r in rels], [kind(r) for r in rels], [manifest["holders"]] * len(rels))))
    done = {rel: shown(x) if "scripted_guis/" in rel else x for rel, x in done.items()}
    for rel, x in done.items():
        if rel in twins: write(ROOT / rel, x)
        elif x != files[rel][1]: p, _, bom, crlf = files[rel]; write(p, x, bom, crlf)
    manifest["templates"] = sorted([k, list(keys)] for k, keys in c.twins)
    for key, refs in c.locref.items():
        have = manifest["text"].setdefault(key, []); have += [r for r in ([None, None] if x is None else list(x) for x in sorted(refs, key=str)) if r not in have]
MIXED = re.compile(r"flag:(?:work_|\$)|is_key_in_variable_map|= (?:\w+:[\w.]+)?var:|scope:kehillah_bk")  # a file worth reading for kehillah_open_book_first
OWN = "common/scripted_triggers/kehillah_book_object_triggers.txt"
HAND = "scope:kehillah_bk_shown ?= { save_temporary_scope_as = kehillah_bk }"
def shown(t):
    """A window hands its book over as kehillah_bk_shown. Were it kehillah_bk itself, the engine would write an error
    in error.log each time a rule under it looks at another book: a passing scope may not have a lasting one's name."""
    puts = []
    for k in parse(t).kids:
        if k.kids is None or not ("_-" in k.key or k.key == "kehillah_lib_show_book"): continue
        for c in k.kids:
            if c.key in ("is_shown", "is_valid", "effect") and "always = yes" not in c.text(t) and HAND not in c.text(t):
                puts.append((c.bs, " " + HAND))
    for at, x in sorted(puts, reverse=True): t = t[:at] + x + t[at:]
    return t
def first(t, mode, holders):
    # A window may ask about a book before one is picked, so a fact is asked for only of a book that is there.
    t = t.replace("scope:kehillah_bk = { has_variable", "scope:kehillah_bk ?= { has_variable")
    return First(t, set(holders), parse(t)).file(mode)
def text(manifest):
    files = {p: read(p) for p in sorted((ROOT / "localization/english").rglob("*.yml"))}
    lines = {m[1]: m[2] for t, *_ in files.values() for l in t.split("\n") if (m := LINE.match(l))}
    T = Text(lines); new = {}
    mine = lambda k: P in k or "authored.authored_01" in k or k.startswith("KEHILLAH_AUTHORED_TITLE_01_")
    for p, (t, *_) in files.items():
        for l in t.split("\n"):
            m = LINE.match(l)
            if not m or not mine(m[1]) or m[1].startswith(("KEHILLAH_AUTHORED_TITLE_", "kehillah_din_cite_log_", "kehillah_lib_lang_vernacular_")): continue
            for ref in ["row", *(None if r[0] is None else tuple(r) for r in manifest["text"].get(m[1], []))]:
                n = len(T.done); T.want(m[1], ref); new.setdefault(p, []).extend(list(T.done)[n:])
    for suf, at in T.langs.items():
        p = next(p for p, ks in new.items() if any("kehillah_lib_language_" in k for k in ks))
        for k, x in (("hebrew", "$language_israelite_name$"), ("Hebrew", "$language_israelite_name$"),  # as the game may spell the flag
                      ("aramaic", "$language_aramaic_name$"), ("vernacular", f"[{at}.Var('kehillah_bk_lang_culture').Culture.GetName] vernacular")):
            k = f"kehillah_bk_lang_{k}_{suf}"; T.done[k] = x; new[p].append(k)
    for p, (t, bom, crlf) in files.items():
        out = [l for l in t.split("\n") if not ((m := LINE.match(l)) and mine(m[1]))]
        if p in new:
            while not out[-1].strip(): out.pop()
            out += ["", ' # A book written in play (scripts/kehillah_open_book.py): "-" the row\'s own book, "-bk" the one in scope:kehillah_bk, "-in_X" the one the variable X names.']
            out += [f' {k}:0 "{T.done[k]}"' for k in new[p]] + [""]
        if out != t.split("\n"): write(p, "\n".join(out), bom, crlf)
def other_rules(fresh, kept, rel):
    """For the tests of a generator of the file rel: its fresh text and the file kept, each as its rules that no written book touches."""
    fresh = first(fresh, kind(Path(rel).as_posix()), json.loads(MANIFEST.read_text(encoding="utf-8"))["holders"])
    a, b = ({k.key: t[k.bs:k.be] for k in parse(t).kids if k.kids is not None} for t in (fresh, kept)); mine = {k for k, x in a.items() if about(k + x)}
    return {k: x.split() for k, x in a.items() if k not in mine}, {k: x.split() for k, x in b.items() if k not in mine and "_-" not in k}
def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {"templates": [], "text": {}}
    script(manifest); text(manifest)
    if CHECK: sys.exit(f"{len(CHANGED)} files are not converted: run this without --check" if CHANGED else 0)
    MANIFEST.write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
if __name__ == "__main__": main()
