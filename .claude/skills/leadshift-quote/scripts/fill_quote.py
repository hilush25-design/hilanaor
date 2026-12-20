#!/usr/bin/env python3
"""Fill Hila's LeadShift AI quote template (.docx exported from Google Drive).

Usage: python3 -I fill_quote.py TEMPLATE.docx OUT.docx --date 20/12/2026 --client "PuzzlePro" --contact "אילן"
Replaces the date line (paraId 00000007) and the "לכבוד" line (paraId 00000008).
Everything else (text, design, "אודות הילה נאור" page with photo and client logos) stays untouched.
"""
import argparse, re, shutil, tempfile, zipfile, os

ap = argparse.ArgumentParser()
ap.add_argument("template"); ap.add_argument("out")
ap.add_argument("--date", required=True); ap.add_argument("--client", required=True)
ap.add_argument("--contact", required=True)
a = ap.parse_args()

def setpara(s, pid, text):
    i = s.find(f'w14:paraId="{pid}"')
    if i < 0:
        raise SystemExit(f"paragraph {pid} not found: template changed, inspect document.xml")
    st = s.rfind("<w:p ", 0, i); en = s.find("</w:p>", st)
    n = [0]
    def rep(m):
        n[0] += 1
        return m.group(1) + (text if n[0] == 1 else "") + "</w:t>"
    p = re.sub(r"(<w:t(?: [^>]*)?>)[^<]*</w:t>", rep, s[st:en])
    return s[:st] + p + s[en:]

tmp = tempfile.mkdtemp()
with zipfile.ZipFile(a.template) as z: z.extractall(tmp)
doc = os.path.join(tmp, "word", "document.xml")
s = open(doc, encoding="utf-8").read()
s = setpara(s, "00000007", f"תאריך: {a.date}    |    תוקף ההצעה: 30 יום ממועד הוצאתה")
s = setpara(s, "00000008", f"לכבוד: {a.client}    |    איש קשר: {a.contact}")
open(doc, "w", encoding="utf-8").write(s)
with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(tmp):
        for f in files:
            full = os.path.join(root, f)
            z.write(full, os.path.relpath(full, tmp))
shutil.rmtree(tmp)
print("ok:", a.out)
