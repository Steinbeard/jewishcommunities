"""Asks whether a work is a written book before asking which of the named works it is.

A variable that names a work holds a flag for a work the mod knows by name and a title for a book written
in play. The engine writes an error each time a title is compared with a flag, and the generators' lists
compare with some 119 of them. This puts the book's own branch first, or asks once before the whole list.
It also compares two works, and looks for a book in a map, by rules that write no error when one is a book
and the other a name, or when nobody has written in the map yet (kehillah_book_object_triggers.txt).
Part of scripts/kehillah_open_book.py, which runs it over every rule. Outcomes do not change.
"""
from __future__ import annotations
import re
# What may hold a written book though no rule beside it says so.
ALSO = {"kehillah_reading_visiting_sage_work", "kehillah_sermon_cited_1", "kehillah_study_finished_work", "kehillah_study_method_work", "kehillah_donate_work",
        "kehillah_study_offer_1_work", "kehillah_study_offer_2_work", "kehillah_study_offer_3_work", "kehillah_mk_active", "kehillah_lib_stand_$G$", "$BASE$"}
FLAG = re.compile(r"flag:(?:work_|\$)")
ASK = re.compile(r"kehillah_(?:bind|is)_book_trigger$")
SCOPE = re.compile(r"(?:scope:|var:|root\b|prev\b|involved_activity$|primary_title$|location$|\$)")
ANY = {"OR", "NOT", "NOR"}
ALL = {"limit", "trigger", "AND", "modifier", "NAND", "trigger_if", "trigger_else_if", "trigger_else", "alternative_limit", "is_shown", "is_valid",
       "is_valid_showing_failures_only", "potential", "allow", "can_pick", "is_available", "filter"}
IF = {"if", "else_if", "trigger_if", "trigger_else_if"}
SAME = ALL | ANY | IF | {"else", "hidden_effect", "custom_tooltip", "custom_description", "text", "triggered_desc", "desc", "first_valid",
                         "value", "add", "subtract", "multiply", "divide", "min", "max"}  # these do not change whose variables are read
MATH = {"value", "add", "subtract", "multiply", "divide", "min", "max"}
last = lambda l: l.rsplit(".", 1)[-1].split(":", 1)[-1] if ":" in l else l
def names(texts):
    """Every variable or parameter that some rule treats as possibly a written book."""
    return ALSO | {last(m[1]) for t in texts for m in re.finditer(r"kehillah_(?:bind|is)_book_trigger = \{ BOOK = ([^\s}]+)", t)}
class First:
    def __init__(self, t, holders, root): self.t, self.H, self.root, self.alone, self.known = t, holders, root, [], {}
    # -- reading. A "whose" is (scopes on the way to it, the variable).
    def named(self, c): return bool(c.kids is None and c.op in ("=", "?=") and c.key and c.val and FLAG.match(c.val) and (":" in c.key or c.key.startswith("$")) and last(c.key) in self.H)
    def asks(self, c): return bool(c.key and ASK.match(c.key) and c.kids and c.kids[0].val)
    def conj(self, c):
        """The statements that must all hold for c to, each with the scopes on the way."""
        if c not in self.known: self.known[c] = list(self.conj_(c))
        return self.known[c]
    def conj_(self, c):
        if c.key in IF or c.key == "text":
            for k in c.kids or ():
                if k.key in ("limit", "trigger"): yield from self.conj(k)
        elif c.kids and c.key in ("AND", "limit", "trigger"):
            for k in c.kids: yield from self.conj(k)
        elif c.kids and c.key and SCOPE.match(c.key):
            for k in c.kids:
                for p, x in self.conj(k): yield (c.key, *p), x
        else: yield (), c
    def dead(self, c, G):
        """Whose name this asks for: it cannot hold when that is a written book. None when G already rules a book out."""
        s = next(((p, x.key) for p, x in self.conj(c) if self.named(x) and (p, x.key) not in G), None)
        return s if s and s not in self.ruled(c) else None
    def book(self, c):
        """(whose, whether nothing else is asked) for a branch about a written book."""
        q = self.conj(c); s = next(((p, x.kids[0].val) for p, x in q if self.asks(x)), None)
        return s and (s, all(self.asks(x) or (x.key, x.val) in (("has_variable", last(s[1])), ("exists", s[1])) for _, x in q))
    def holds(self, x): return x == "this" or ((":" in x or x.startswith("$")) and last(x) in self.H)
    def same(self, c):
        """One work compared with another, either of which may be a written book."""
        if c.op in ("=", "?=") and c.key and c.val and c.key not in ("value", "target", "key") and self.holds(c.key):
            if c.val == "scope:kehillah_bk" and c.key != "this": return f"kehillah_is_this_book_trigger = {{ WORK = {c.key} }}"
            if c.val != "this" and not c.val.startswith("$") and self.holds(c.val): return f"kehillah_same_work_trigger = {{ A = {c.key} B = {c.val} }}"
        return c.text(self.t)
    def ruled(self, c):
        """What is certainly not a written book once c holds. (Or certainly is: then no name is asked for either.)"""
        for p, x in self.conj(c):
            if self.asks(x): yield p, x.kids[0].val
            elif x.key == "NOT" and len(x.kids) == 1:
                q = self.conj(x.kids[0])
                if len(q) == 1 and self.asks(q[0][1]): yield p + q[0][0], q[0][1].kids[0].val
    @staticmethod
    def no(s):
        r = f"kehillah_is_book_trigger = {{ BOOK = {s[1]} }}"
        for k in reversed(s[0]): r = f"{k} = {{ {r} }}"
        return f"NOT = {{ {r} }}"
    # -- writing
    def inner(self, n, G, kind):
        parts, at = [], n.bs
        for c in n.kids: parts.append((self.t[at:c.s], c)); at = c.e
        return {"all": self.all, "any": self.any, "do": self.do, "texts": self.texts}[kind](parts, G) + self.t[at:n.be]
    def one(self, c, G, trig, key=None):
        t = self.t; k = c.key or ""
        if c.kids is None: return self.same(c)
        if k == "is_key_in_variable_map":
            v = {x.key: x.val for x in c.kids}; return f"kehillah_map_has_trigger = {{ MAP = {v['name']} KEY = {v['target']} }}"
        if k in SAME: H = set(G)
        else: H = {s for s in G if not s[0] and not s[1].startswith("var:")} | {(s[0][1:], s[1]) for s in G if s[0] and s[0][0] == k}
        if k in IF: H |= set(self.ruled(c))
        kind = "any" if k in ANY else "all" if k in ALL or k.startswith("any_") or (trig and k not in MATH) else "do"
        return ((key or k) + t[c.s + len(k):c.bs] if c.key else t[c.s:c.bs]) + self.inner(c, H, kind) + t[c.be:c.e]
    def all(self, parts, G):
        """Statements that must all hold: the engine stops at the first that does not."""
        G, out = set(G), []
        for ws, c in parts:
            pre = ""
            if self.named(c) and ((), c.key) not in G: pre = self.no(((), c.key)) + " "; G.add(((), c.key)); self.alone.append(c)
            out.append(ws + pre + self.one(c, G, True)); G |= set(self.ruled(c)) if c.key not in IF else set()
        return "".join(out)
    def any(self, parts, G):
        """Statements of which one is enough."""
        groups, put = {}, {}
        for i, (_, c) in enumerate(parts):
            if s := self.dead(c, G): groups.setdefault(s, []).append(i)
        for s, ix in groups.items():
            rows = [self.one(parts[i][1], G | {s}, True) for i in ix]; put.update(dict.fromkeys(ix))
            # A list is passed over with trigger_if: to write a tooltip the game reads every line of a rule, those after a failed one too.
            put[ix[0]] = f"AND = {{ {self.no(s)} {rows[0]} }}" if len(rows) == 1 else f"AND = {{ trigger_if = {{ limit = {{ {self.no(s)} }} OR = {{ {(parts[ix[1]][0] or ' ').join(rows)} }} }} trigger_else = {{ always = no }} }}"
        return "".join(ws + (put[i] if i in put else self.one(c, G, True)) for i, (ws, c) in enumerate(parts) if put.get(i, "") is not None)
    def do(self, parts, G):
        """Statements done, or added up, in order. An if with what follows from it is one."""
        units, out, i = [], [], 0
        for p in parts:
            if p[1].key in ("else_if", "else") and units and units[-1][0][1].key == "if": units[-1].append(p)
            else: units.append([p])
        while i < len(units):
            u = units[i]; s = self.whole(u, G); j = i + 1
            while s and j < len(units) and self.whole(units[j], G) == s: j += 1
            run = [p for v in units[i:j] for p in v]
            if len(run) > 1 and s: out.append(f"{run[0][0]}if = {{ limit = {{ {self.no(s)} }}{self.do(run, G | {s})} }}")
            elif u[0][1].key == "if": out.append(self.chain(u, G))
            else: out.append(u[0][0] + self.one(u[0][1], G, False)); j = i + 1
            i = j
        return "".join(out)
    def whole(self, u, G):
        """Whose name every branch of this if asks for."""
        if u[0][1].key != "if": return None
        s = self.dead(u[0][1], G); return s if s and all(c.key != "else" and self.dead(c, G) == s for _, c in u) else None
    def early(self, u, G):
        """The branches about a written book go before those that ask for a name."""
        u = list(u)
        for s in dict.fromkeys(d for _, c in u if c.key != "else" and (d := self.dead(c, G))):
            first = next(i for i, (_, c) in enumerate(u) if self.dead(c, G) == s); late = [i for i, (_, c) in enumerate(u) if i > first and c.key != "else" and (b := self.book(c)) and b[0] == s]
            if late: assert all(self.dead(c, G) == s or (self.book(c) or (0,))[0] == s for _, c in u[first:late[-1]]), self.t[u[0][1].s:u[0][1].s + 300]
            for n, i in enumerate(late): u.insert(first + n, u.pop(i))
        return u
    def chain(self, u, G):
        out, H = [], set(G)
        for i, (ws, c) in enumerate(self.early(u, G)):
            out.append(ws + self.one(c, H, False, "else" if c.key == "else" else "else_if" if i else "if")); b = c.key != "else" and self.book(c)
            if b and b[1]: H.add(b[0])
        return "".join(out)
    def texts(self, parts, G):
        """The lines of a customizable text: the first that holds is shown."""
        rows = self.early([p for p in parts if p[1].key == "text"], G); place = iter(rows); out, H = [], set(G)
        *asked, end = rows; whose = {self.dead(c, G) for _, c in asked}; key = [k.val for k in end[1].kids if k.key == "localization_key"]
        if len(asked) > 2 and len(whose) == 1 and None not in whose and not self.conj(end[1]) and len(key) == 1:  # no line for a book: it is told by the last one
            s = whose.pop(); out.append(f"{rows[0][0]}text = {{ trigger = {{ {self.no(s)[8:-2]} }} localization_key = {key[0]} }}"); H.add(s)
        for ws, c in parts:
            if c.key == "text":
                ws, c = next(place); out.append(ws + self.one(c, H, False)); b = self.book(c)
                if b and b[1]: H.add(b[0])
            else: out.append(ws + c.text(self.t))
        return "".join(out)
    def file(self, mode):
        out, at = [], 0
        for c in self.root.kids:
            if c.kids is None: continue
            kind = "all" if mode == "trigger" else "texts" if mode == "cloc" else "do"
            out += [self.t[at:c.bs], self.inner(c, set(), kind)]; at = c.be
        return "".join(out) + self.t[at:]
