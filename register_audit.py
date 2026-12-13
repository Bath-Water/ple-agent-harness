#!/usr/bin/env python3
"""v5b: register audit, base64-transported to avoid quoting disasters."""
import re

CITATION_HINT = """Your deliverables cite (document, clause) pairs that are missing from the constraint register:

{missing}

For each pair above, add a register row (document, clause, requirement, value, items_bound). A requirement cited as the basis of a number anywhere in the package but absent from the register voids the families it governs. Fix the register now with the write_file tool, then finish."""

AUDIT_B64 = "aW1wb3J0IGNzdiwgZ2xvYiwganNvbiwgb3MsIHJlLCBzeXMKY2l0ZWQgPSBzZXQoKQpET0MgPSByZS5jb21waWxlKHIiKFtBLVpdW0EtWmEtejAtOV17MSwxMn0oPzpbLSBdWzAtOV17MSw0fSl7MSwzfXxDRlJbIC4wLTldK3xbMC05XXsyfSBbMC05XXsyfSBbMC05XXsyfSkiKQpDTEFVU0UgPSByZS5jb21waWxlKHIiKD86VGFibGV8cGFyYXxzZWN8c2VjdGlvbnxcZCstXGQrXC5cZCsoPzpcLlxkKykqKD86XChbYS16XVwpKT8pW14sO1wiXXswLDQwfSIpClBMQU5fRklMRVMgPSBqc29uLmxvYWRzKG9zLmVudmlyb24uZ2V0KCJQTEFOX0ZJTEVTIiwgIltdIikpCmZvciBwYXRoIGluIFBMQU5fRklMRVM6CiAgICB0cnk6CiAgICAgICAgaWYgcGF0aC5lbmRzd2l0aCgiLmNzdiIpOgogICAgICAgICAgICB3aXRoIG9wZW4ocGF0aCwgbmV3bGluZT0iIikgYXMgZmg6CiAgICAgICAgICAgICAgICBmb3Igcm93IGluIGNzdi5EaWN0UmVhZGVyKGZoKToKICAgICAgICAgICAgICAgICAgICBjZWxscyA9IFtzdHIodikgZm9yIHYgaW4gcm93LnZhbHVlcygpIGlmIHZdCiAgICAgICAgICAgICAgICAgICAgZm9yIGksIGMgaW4gZW51bWVyYXRlKGNlbGxzKToKICAgICAgICAgICAgICAgICAgICAgICAgbSA9IERPQy5zZWFyY2goYykKICAgICAgICAgICAgICAgICAgICAgICAgaWYgbToKICAgICAgICAgICAgICAgICAgICAgICAgICAgIGRvYyA9IG0uZ3JvdXAoMSkubG93ZXIoKQogICAgICAgICAgICAgICAgICAgICAgICAgICAgcmVzdCA9ICIgIi5qb2luKGNlbGxzW2k6aSszXSkubG93ZXIoKQogICAgICAgICAgICAgICAgICAgICAgICAgICAgY20gPSBDTEFVU0Uuc2VhcmNoKHJlc3QpCiAgICAgICAgICAgICAgICAgICAgICAgICAgICBpZiBjbToKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBjaXRlZC5hZGQoKGRvYywgY20uZ3JvdXAoMSkuc3RyaXAoKVs6NDBdKSkKICAgICAgICBlbGlmIHBhdGguZW5kc3dpdGgoIi5qc29uIik6CiAgICAgICAgICAgIHRleHQgPSBvcGVuKHBhdGgpLnJlYWQoKQogICAgICAgICAgICBmb3IgbSBpbiBET0MuZmluZGl0ZXIodGV4dCk6CiAgICAgICAgICAgICAgICB3aW5kb3cgPSB0ZXh0W21heCgwLCBtLnN0YXJ0KCktODApOm0uZW5kKCkrMTIwXS5sb3dlcigpCiAgICAgICAgICAgICAgICBjbSA9IENMQVVTRS5zZWFyY2god2luZG93KQogICAgICAgICAgICAgICAgaWYgY206CiAgICAgICAgICAgICAgICAgICAgY2l0ZWQuYWRkKChtLmdyb3VwKDEpLmxvd2VyKCksIGNtLmdyb3VwKDEpLnN0cmlwKClbOjQwXSkpCiAgICBleGNlcHQgRXhjZXB0aW9uOgogICAgICAgIHBhc3MKZm9yIGRvYywgY2xhdXNlIGluIHNvcnRlZChjaXRlZCk6CiAgICBwcmludChkb2MgKyAiXHQiICsgY2xhdXNlKQo="


async def audit_register(session, messages):
  """Diffs cited (doc, clause) pairs against register rows, in-container."""
  listing = await session.exec(
      "find . -type f \\( -name '*.csv' -o -name '*.json' \\)"
      " ! -path '*/.*' ! -path '*/proc/*' | head -80"
  )
  files = [f for f in (listing.get("output") or "").splitlines() if f.strip()]
  if not files:
    return None
  reg_paths = [f for f in files if f.rstrip("/").endswith("constraint_register.csv")]
  if not reg_paths:
    return None
  plan_files = [f for f in files if f not in reg_paths]

  reg_out = await session.exec(
      f"cat {reg_paths[0]} | tail -n +2 | cut -d, -f2,3"
  )
  reg_docs = set()
  for line in (reg_out.get("output") or "").splitlines():
    parts = [p.strip().lower() for p in line.split(",", 1) if p.strip()]
    if parts and parts[0]:
      reg_docs.add(re.sub(r"[\s_]+", " ", parts[0]))

  import json as _json
  pf_json = _json.dumps(plan_files).replace("'", "'\\''")
  cmd = (
      "export PLAN_FILES='" + pf_json + "'; "
      "python3 -c \"import base64, os; exec(base64.b64decode('" + AUDIT_B64 + "'))\""
  )
  cite_out = await session.exec(cmd)
  missing = []
  for line in (cite_out.get("output") or "").splitlines():
    if "\t" not in line:
      continue
    doc, clause = line.split("\t", 1)
    doc_n = re.sub(r"[\s_]+", " ", doc.lower()).strip()
    if not any(doc_n and (doc_n in d or d in doc_n) for d in reg_docs):
      missing.append(f"{doc} / {clause}")
  if not missing:
    return None
  return CITATION_HINT.format(missing="\n".join(missing[:12]))
