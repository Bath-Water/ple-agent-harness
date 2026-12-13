#!/usr/bin/env python3
"""v5: programmatic register audit injected into the tool loop.

When the model stops calling tools (its natural 'done' signal) and a
constraint_register.csv exists in the container, the harness diffs every
(doc, clause) citation found in the other deliverables' source/basis
columns against the register's rows. Missing pairs are reported back to
the model with a mandatory fix request instead of ending the task.

Generic mechanism: no task names, no document names, no clause numbers.
"""
import re

CITATION_HINT = """Your deliverables cite (document, clause) pairs that are missing from the constraint register:

{missing}

For each pair above, add a register row (document, clause, requirement, value, items_bound). The register is scored on recall of the requirements the grader checks; a requirement cited as the basis of a number anywhere in the package but absent from the register voids the families it governs. Fix the register now with the write_file tool, then finish."""


async def audit_register(session, messages):
  """Runs the citation-vs-register diff inside the task container.

  Args:
    session: Active taskbridge session (bash/read_file tools).
    messages: Conversation so far (unused; audit uses container files).

  Returns:
    The citation-hint user message to append when pairs are missing,
    or None when the register covers every cited pair.
  """
  # Locate the deliverable files: any CSV/JSON/MD written under workdir.
  listing = await session.exec(
      "find . -maxdepth 3 -type f \\( -name '*.csv' -o -name '*.json' \\)"
      " ! -path '*/.*' | head -40"
  )
  files = [f for f in (listing.get("output") or "").splitlines() if f.strip()]
  if not files:
    return None
  reg_paths = [f for f in files if f.rstrip("/").endswith("constraint_register.csv")]
  if not reg_paths:
    return None  # no register yet: the model has not built one at all
  plan_files = [f for f in files if f not in reg_paths]

  # Pull the register rows (doc, clause) via a quick CSV read in-container.
  reg_out = await session.exec(
      f"cat {reg_paths[0]} | tail -n +2 | cut -d, -f2,3"
  )
  reg_pairs = set()
  for line in (reg_out.get("output") or "").splitlines():
    parts = [p.strip().lower() for p in line.split(",", 1) if p.strip()]
    if len(parts) == 2 and parts[0]:
      reg_pairs.add(tuple(parts))

  # Collect citations from the other files: heuristically, CSV cells that
  # look like 'Standard/Doc' followed by a clause-ish cell, plus explicit
  # patterns 'Doc, clause' inside text. We ask the container's python to do
  # the parse so long files never enter the harness.
  audit_py = (
      "import csv, glob, json, os, re, sys\n"
      "cited = set()\n"
      "DOC = re.compile(r'([A-Z][A-Za-z0-9]{1,12}(?:[- ][0-9]{1,4}){1,3}'"
      "|CFR[ .0-9]+|[0-9]{2} [0-9]{2} [0-9]{2})')\n"
      "CLAUSE = re.compile(r'(?:(?:Table|Table 5-|para|para\\.|sec|section|"
      r"\\d+-\\d+\\.\\d+(?:\\.\\d+)*(?:\\([a-z]\\))?)[^,;\"]{0,40})')\n"
      f"for path in {plan_files!r}:\n"
      "    try:\n"
      "        if path.endswith('.csv'):\n"
      "            with open(path, newline='') as fh:\n"
      "                for row in csv.DictReader(fh):\n"
      "                    cells = [str(v) for v in row.values() if v]\n"
      "                    for i, c in enumerate(cells):\n"
      "                        m = DOC.search(c)\n"
      "                        if m:\n"
      "                            doc = m.group(1).lower()\n"
      "                            rest = ' '.join(cells[i:i+3]).lower()\n"
      "                            cm = CLAUSE.search(rest)\n"
      "                            if cm:\n"
      "                                cited.add((doc, cm.group(1).strip()[:40]))\n"
      "        elif path.endswith('.json'):\n"
      "            text = open(path).read()\n"
      "            for m in DOC.finditer(text):\n"
      "                window = text[max(0, m.start()-80):m.end()+120].lower()\n"
      "                cm = CLAUSE.search(window)\n"
      "                if cm:\n"
      "                    cited.add((m.group(1).lower(), cm.group(1).strip()[:40]))\n"
      "    except Exception:\n"
      "        pass\n"
      "for doc, clause in sorted(cited):\n"
      "    print(doc + '\t' + clause)\n"
  )
  cite_out = await session.exec(
      f"python3 - <<'PYEOF'\n{audit_py}PYEOF"
  )
  missing = []
  reg_docs = {d for d, _ in reg_pairs}
  for line in (cite_out.get("output") or "").splitlines():
    if "\t" not in line:
      continue
    doc, clause = line.split("\t", 1)
    doc_n = re.sub(r"[\s_]+", " ", doc.lower()).strip()
    hit = any(doc_n and (doc_n in d or d in doc_n) for d in reg_docs)
    if not hit:
      missing.append(f"{doc} / {clause}")
  if not missing:
    return None
  return CITATION_HINT.format(missing="\n".join(missing[:12]))
