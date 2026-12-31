#!/usr/bin/env python3
"""Checks that every quote in your list was really said, by the buyer, in the call you name.

  python3 check_quotes.py quotes.csv            exit 0 = all good, 1 = fix the lines shown
  python3 check_quotes.py --selftest

Call files are plain text, one line per turn: "Dana: We tried that twice."
The "call" column is the path to the file, seen from the folder of the CSV.
Two dots with spaces ( .. ) mark a cut inside a quote. No internet, no extra packages.
"""
import csv, os, re, sys, tempfile

FIELDS = ["quote", "bought", "tells_us", "who", "call", "call_date", "may_name", "post_type", "post_idea"]
BOUGHT = {"yes", "no", "open", "yes, not paid"}
TELLS = {"why they bought", "objection", "pain", "dream outcome"}
NAME = {"yes", "ask first", "no"}
POST = {"", "if i were you", "case study", "public pitch"}


def norm(s):
    s = s.lower().replace("\u2019", "'").replace("\u2018", "'")
    s = re.sub(r"[^\w'$%\u20ac\u00a3]+", " ", s)
    return " " + " ".join(s.split()) + " "


def turns(path):
    """[(speaker or None, text)], a line without a label belongs to the speaker before it."""
    out = []
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = re.sub(r"^\s*\[?\d{1,2}:\d{2}(:\d{2})?\]?\s*", "", line.strip())
            if not line:
                continue
            m = re.match(r"([^\W\d_][\w .'-]{0,40}):\s+(.*)", line)
            if m:
                out.append((m.group(1).strip().lower(), m.group(2)))
            elif out:
                out[-1] = (out[-1][0], out[-1][1] + " " + line)
            else:
                out.append((None, line))
    return out


def said(quote, text):
    """Every part of the quote is in the text, in order, on whole words."""
    pos, parts = 0, [norm(p) for p in re.split(r"\s\.\.\s", quote)]
    if not any(p.strip() for p in parts):
        return False
    for p in parts:
        i = text.find(p, pos)
        if i < 0:
            return False
        pos = i + len(p) - 1
    return True


def check(path):
    problems, sides, seen, n = [], {}, set(), 0
    folder = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in FIELDS if c not in (reader.fieldnames or [])]
        if missing:
            return 0, ["missing columns: " + ", ".join(missing)]
        for row in reader:
            n += 1
            row = {k: (v or "").strip() for k, v in row.items() if k}
            q, bad = row["quote"], lambda why: problems.append(f'line {reader.line_num}: {why}: "{q[:70]}"')
            for col, allowed in (("bought", BOUGHT), ("tells_us", TELLS), ("may_name", NAME), ("post_type", POST)):
                if row[col].lower() not in allowed:
                    bad(f'"{row[col]}" is not a valid {col}')
            if row["tells_us"].lower() == "why they bought" and row["bought"].lower() in ("no", "open"):
                bad("a reason to buy from someone who did not buy")
            if norm(q) in seen:
                bad("same quote twice")
            seen.add(norm(q))
            sides.setdefault(row["call"], set()).add(row["bought"].lower())
            call = os.path.join(folder, row["call"])
            if not row["call"] or not os.path.isfile(call):
                bad(f'call file not found ({row["call"] or "empty"})')
                continue
            t, who = turns(call), row["who"].lower()
            everyone = {s for s, _ in t if s}
            if who not in everyone:
                bad(f'"{row["who"]}" does not speak in {row["call"]}')
            elif not any(said(q, norm(x)) for s, x in t if s == who):
                others = [s for s, x in t if s != who and said(q, norm(x))]
                bad(f"said by {others[0]}, not by {who}" if others else "not in the call, word for word")
    for call, s in sides.items():
        if len(s) > 1:
            problems.append(f'{call} is sorted two ways: {", ".join(sorted(s))}')
    if not n:
        problems.append("the list is empty")
    return n, problems


def selftest():
    call = "Seller: You want someone to push you.\nDana: Yes. I can't do this on my own.\nWe tried it twice, honestly, and it died.\n"
    base = dict(bought="yes", tells_us="why they bought", who="Dana", call="c.txt", call_date="", may_name="ask first", post_type="", post_idea="")
    cases = [("exact", {"quote": "I can't do this on my own."}, True),
             ("curly apostrophe", {"quote": "I can\u2019t do this on my own"}, True),
             ("marked cut", {"quote": "We tried it twice .. and it died"}, True),
             ("reworded", {"quote": "I cannot do this alone"}, False),
             ("seller's words", {"quote": "You want someone to push you"}, False),
             ("half a word", {"quote": "We tried it twi"}, False),
             ("cut in wrong order", {"quote": "it died .. We tried"}, False),
             ("empty quote", {"quote": ""}, False),
             ("lost call as reason to buy", {"quote": "it died", "bought": "no"}, False),
             ("unsorted", {"quote": "it died", "bought": ""}, False),
             ("missing call", {"quote": "it died", "call": "x.txt"}, False)]
    ok = True
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "c.txt"), "w", encoding="utf-8").write(call)
        p = os.path.join(d, "q.csv")

        def run(rows):
            with open(p, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
            return not check(p)[1]
        for name, change, want in cases:
            good = run([{**base, **change}]) == want
            ok &= good
            print("ok  " if good else "FAIL", name)
        two = [{**base, "quote": "it died"}, {**base, "quote": "Yes", "bought": "open", "tells_us": "pain"}]
        good = not run(two); ok &= good
        print("ok  " if good else "FAIL", "one call sorted two ways")
        good = not run([]); ok &= good
        print("ok  " if good else "FAIL", "empty list")
    return ok


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    count, issues = check(sys.argv[1])
    print("\n".join(issues) if issues else f"{count} quotes checked. Every one was said by the buyer, word for word.")
    sys.exit(1 if issues else 0)
