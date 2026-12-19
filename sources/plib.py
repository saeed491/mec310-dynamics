"""Problem book for the lecture notes: every problem pair is written here in Python, with its numbers
computed in code. save() writes problems.json (structure, text, equation keys) and adds the solution
equations to the topic's equation dictionary for eqlib.to_json.

Problem dict:
    title   short title
    text    list of paragraphs (strings; **bold**, *italic*, _{sub}, ^{sup} allowed)
    fig     optional (file, width_in, height_in, label, caption) shown with the statement
    steps   list of ("Step text", [latex, ...]) or ("note", "paragraph")
    answer  one-line summary of the final answers
    check   optional "check it" pointer (notebook cell, app page or library call)
    lines   working-space lines for a Your Turn (default 10)
"""
import json, re


class Book:
    def __init__(self, topic):
        self.topic = topic
        self.items = []        # pairs
        self.more = []         # extra practice (statement + answer)
        self.eq = {}
        self.cardset = {}      # equation cards for the side column: num -> {label, key}
        self.use = {}          # pair num -> {"A": [...], "B": [...]}

    def pair(self, num, section, A, B):
        self.items.append({"num": num, "section": str(section), "A": A, "B": B})

    def card(self, num, label, tex):
        """An 'equation needed' card shown in the side column of a problem box."""
        k = f"k{self.topic}_" + re.sub(r"\W", "_", num)
        self.eq[k] = tex
        self.cardset[num] = {"label": label, "key": k}

    def uses(self, num, A, B=None):
        self.use[num] = {"A": A, "B": B if B is not None else A}

    def extra(self, code, title, text, answer):
        self.more.append({"code": code, "title": title, "text": text, "answer": answer})

    @staticmethod
    def _subs(t):
        """v_max -> v_{max}, v_B/A -> v_{B/A} (only for prose fields, never code)."""
        return re.sub(r"(?<=[A-Za-zα-ωθ])_(?!\{)([A-Za-z0-9/α-ωθ]+)", r"_{\1}", t)

    def _keys(self, prob, tag):
        out = []
        for i, st in enumerate(prob.get("steps", [])):
            head, body = st
            if head == "note":
                out.append({"kind": "note", "text": self._subs(body)})
                continue
            keys = []
            parts = []
            for tex in (body if isinstance(body, list) else [body]):
                # one equation per line, as on the board: split "A, \qquad B" into A / B
                for piece in re.split(r"\\qquad", tex):
                    piece = re.sub(r"[,;]\s*(\\[,;:!])?\s*$", "", piece.strip())
                    if piece:
                        parts.append(piece)
            for j, tex in enumerate(parts):
                k = f"q{self.topic}_{tag}_{i}_{j}"
                self.eq[k] = tex
                keys.append(k)
            out.append({"kind": "step", "text": self._subs(head), "eqs": keys})
        return out

    def save(self, theory_eq, pjson="problems.json"):
        data = {"pairs": [], "more": [dict(m, answer=self._subs(m["answer"]), text=self._subs(m["text"])) for m in self.more]}
        for it in self.items:
            n = re.sub(r"\W", "_", it["num"])
            rec = {"num": it["num"], "section": it["section"]}
            for side in ("A", "B"):
                p = dict(it[side])
                p["steps"] = self._keys(p, f"{n}{side}")
                p["text"] = [self._subs(t) for t in p["text"]]
                p["answer"] = self._subs(p.get("answer", ""))
                p["uses"] = self.use.get(it["num"], {}).get(side, [])
                for c in p["uses"]:
                    assert c in self.cardset, f"unknown card {c} in pair {it['num']}"
                rec[side] = p
            data["pairs"].append(rec)
        data["cards"] = self.cardset
        json.dump(data, open(pjson, "w"), ensure_ascii=False, indent=1)
        eq = dict(theory_eq); eq.update(self.eq)
        print(f"{len(self.items)} pairs, {len(self.more)} extra, {len(self.eq)} solution equations -> {pjson}")
        return eq
