"""v10 audit: clause-matrix enumeration from governing PDFs."""
import re

CLAUSE_HINT = """Your constraint register does not cover the governing library:

{coverage}

Clause headings that exist in the library but appear nowhere in your register:

{missing_clauses}

The register is graded per numbered clause across every governing document: a requirement absent from the register voids the families it governs even when the document is cited for something else. Go through the list above, decide for each clause whether your plan applied it, and file a register row for every clause you applied, with its clause number and the value you used. Fix the register now with the write_file tool, then finish."""

XCHECK_B64 = "aW1wb3J0IG9zCmZyb20gb3BlbnB5eGwgaW1wb3J0IGxvYWRfd29ya2Jvb2sKd2IgPSBsb2FkX3dvcmtib29rKG9zLmVudmlyb25bJ1JFR19QQVRIJ10sIHJlYWRfb25seT1UcnVlKQp0Z3QgPSBuZXh0KChuIGZvciBuIGluIHdiLnNoZWV0bmFtZXMgaWYgJ3JlZ2lzdGVyJyBpbiBuLmxvd2VyKCkpLCBOb25lKQppZiB0Z3Q6CiAgICByb3dzID0gd2JbdGd0XS5pdGVyX3Jvd3ModmFsdWVzX29ubHk9VHJ1ZSkKICAgIGhkciA9IFtzdHIoaCBvciAnJykubG93ZXIoKSBmb3IgaCBpbiAobmV4dChyb3dzLCBOb25lKSBvciBbXSldCiAgICBkaSA9IGhkci5pbmRleCgnZG9jdW1lbnQnKSBpZiAnZG9jdW1lbnQnIGluIGhkciBlbHNlIDEKICAgIGNpID0gaGRyLmluZGV4KCdjbGF1c2UnKSBpZiAnY2xhdXNlJyBpbiBoZHIgZWxzZSAyCiAgICBmb3IgciBpbiByb3dzOgogICAgICAgIGlmIHIgYW5kIGxlbihyKSA+IG1heChkaSwgY2kpIGFuZCAocltkaV0gb3IgcltjaV0pOgogICAgICAgICAgICBwcmludChzdHIocltkaV0gb3IgJycpICsgJ3wnICsgc3RyKHJbY2ldIG9yICcnKSk="
EXTRACT_B64 = "aW1wb3J0IGpzb24sIG9zLCByZSwgc3lzCmltcG9ydCBmaXR6ClNUQU5EQVJEU19ESVJTID0ganNvbi5sb2Fkcyhvcy5lbnZpcm9uLmdldCgnU1RBTkRBUkRTX0RJUlMnLCAnW10nKSkKSEVBRCA9IHJlLmNvbXBpbGUocideKD86XGR7MSwyfS1cZHsxLDJ9XC5cZHsxLDJ9KD86XC5cZHsxLDJ9KSooPzpcKFthLXpdXCkpP3xcZHsxLDJ9XC5cZHsxLDJ9KD86XC5cZHsxLDJ9KSooPzpcKFthLXpdXCkpP3xUYWJsZVxzK1xkezEsMn0tXGR7MSwyfXxUYWJsZVxzK1xkezEsMn0pWy5cc11ccyooLnszLDkwfSkkJykKTElNSVQgPSAyMjAKZm9yIGQgaW4gU1RBTkRBUkRTX0RJUlM6CiAgICBpZiBub3Qgb3MucGF0aC5pc2RpcihkKToKICAgICAgICBjb250aW51ZQogICAgZm9yIGZuIGluIHNvcnRlZChvcy5saXN0ZGlyKGQpKToKICAgICAgICBpZiBub3QgZm4ubG93ZXIoKS5lbmRzd2l0aCgnLnBkZicpOgogICAgICAgICAgICBjb250aW51ZQogICAgICAgIHBhdGggPSBvcy5wYXRoLmpvaW4oZCwgZm4pCiAgICAgICAgZG9jX2xhYmVsID0gcmUuc3ViKHInX1xkezR9LiokJywgJycsIGZuKS5yZXBsYWNlKCdfJywgJyAnKQogICAgICAgIG91dCA9IFtdCiAgICAgICAgdHJ5OgogICAgICAgICAgICBwZGYgPSBmaXR6Lm9wZW4ocGF0aCkKICAgICAgICAgICAgZm9yIHBhZ2UgaW4gcGRmOgogICAgICAgICAgICAgICAgZm9yIGxpbmUgaW4gcGFnZS5nZXRfdGV4dCgpLnNwbGl0bGluZXMoKToKICAgICAgICAgICAgICAgICAgICBsaW5lID0gbGluZS5zdHJpcCgpCiAgICAgICAgICAgICAgICAgICAgbSA9IEhFQUQubWF0Y2gobGluZSkgaWYgbGluZSBlbHNlIE5vbmUKICAgICAgICAgICAgICAgICAgICBpZiBtOgogICAgICAgICAgICAgICAgICAgICAgICB0aXRsZSA9IG0uZ3JvdXAoMSkuc3RyaXAoKQogICAgICAgICAgICAgICAgICAgICAgICBpZiBsZW4odGl0bGUpID4gMzoKICAgICAgICAgICAgICAgICAgICAgICAgICAgIG91dC5hcHBlbmQobS5ncm91cCgwKS5zcGxpdChjaHIoMzIpKjIpWzBdLnN0cmlwKCkgKyAnIDo6ICcgKyB0aXRsZVs6ODBdKQogICAgICAgICAgICAgICAgaWYgbGVuKG91dCkgPj0gTElNSVQ6CiAgICAgICAgICAgICAgICAgICAgYnJlYWsKICAgICAgICBleGNlcHQgRXhjZXB0aW9uOgogICAgICAgICAgICBwYXNzCiAgICAgICAgZm9yIGMgaW4gb3V0WzpMSU1JVF06CiAgICAgICAgICAgIHByaW50KGRvY19sYWJlbCArIGNocig5KSArIGMp"


def _b64(text):
    import base64
    return base64.b64encode(text.encode()).decode()


def _norm(s):
    return re.sub(r"[\s_-]+", " ", s.lower()).strip()


async def audit_register(session, messages):
    listing = await session.exec(
        "find . -type f -name *.csv -o -name *.json -o -name *.xlsx "
        "| grep -v /proc/ | head -80"
    )
    files = [f for f in (listing.get("output") or "").splitlines() if f.strip()]
    if not files:
        return None
    reg_paths = [f for f in files if "register" in f.lower()]
    if not reg_paths:
        return None

    reg_pairs = set()
    if reg_paths[0].endswith(".csv"):
        reg_out = await session.exec(
            "cat %s | tail -n +2 | cut -d, -f2,3" % reg_paths[0]
        )
        for line in (reg_out.get("output") or "").splitlines():
            if "," in line:
                d, c = line.split(",", 1)
                reg_pairs.add((d.strip().lower(), c.strip().lower()))
    else:
        cmd = ("REG_PATH=%s python3 -c " % reg_paths[0]) + chr(34) + \
              "import base64; exec(base64.b64decode(" + chr(39) + XCHECK_B64 + chr(39) + "))" + chr(34)
        reg_out = await session.exec(cmd)
        for line in (reg_out.get("output") or "").splitlines():
            if "|" in line:
                d, c = line.split("|", 1)
                reg_pairs.add((d.strip().lower(), c.strip().lower()))

    dirs_out = await session.exec(
        "find . -maxdepth 4 -type d -iname *criteria* -o -type d -iname *standard* "
        "-o -type d -iname *codes* -o -type d -iname *dod* -o -type d -iname *ufgs* | head -12"
    )
    std_dirs = [d for d in (dirs_out.get("output") or "").splitlines() if d.strip()]
    if not std_dirs:
        dirs_out = await session.exec(
            "for d in $(find . -type d -not -path *.git* | head -60); do "
            "n=$(ls $d 2>/dev/null | grep -ci .pdf$); "
            "test $n -ge 2 && echo $d; done | head -8"
        )
        std_dirs = [d for d in (dirs_out.get("output") or "").splitlines() if d.strip()]

    import json as _json
    sd_json = _json.dumps(std_dirs).replace(chr(39), chr(39))
    cmd = ("STANDARDS_DIRS=%s python3 -c " % sd_json) + chr(34) + \
          "import base64, os; exec(base64.b64decode(" + chr(39) + EXTRACT_B64 + chr(39) + "))" + chr(34)
    ext_out = await session.exec(cmd)
    ext_lines = (ext_out.get("output") or "").splitlines()

    ext_docs = {}
    for line in ext_lines:
        if chr(9) in line:
            doc, clause = line.split(chr(9), 1)
            ext_docs.setdefault(doc.lower(), []).append(clause)

    reg_docs = {_norm(d) for d, _ in reg_pairs}
    missing_doc_lines = []
    for ed, clauses in sorted(ext_docs.items()):
        ned = _norm(ed)
        hit = any(ned and (ned in rd or rd in ned) for rd in reg_docs)
        if not hit:
            missing_doc_lines.append("- %s: %d numbered clauses (e.g. %s)" % (ed, len(clauses), clauses[0][:60]))

    missing_clause_lines = []
    for ed, clauses in sorted(ext_docs.items()):
        ned = _norm(ed)
        filed = set()
        for d, c in reg_pairs:
            nd = _norm(d)
            if ned and (ned in nd or nd in ned):
                filed.add(_norm(c))
        for c in clauses:
            num = c.split("::")[0].strip().lower()
            if num and not any(num in f or f in num for f in filed):
                missing_clause_lines.append("%s: %s" % (ed, c[:90]))

    if not missing_doc_lines and not missing_clause_lines:
        return None
    parts = []
    if missing_doc_lines:
        parts.append("Documents never cited in the register:\n" + "\n".join(missing_doc_lines[:10]))
    if missing_clause_lines:
        parts.append("Clause headings present in the library but not in the register:\n" + "\n".join(missing_clause_lines[:18]))
    return CLAUSE_HINT.format(
        coverage=parts[0] if missing_doc_lines else "(all cited)",
        missing_clauses=parts[-1] if missing_clause_lines else "(none)",
    )
