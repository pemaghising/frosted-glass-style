"""Builds dist/lfglass-gemini.zip, the file people upload in the Gemini app.
python scripts/pack_gemini.py"""
import os, zipfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = os.path.join(R, 'dist', 'lfglass-gemini.zip')
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:   # SKILL.md at the top; no scripts, Gemini refuses skills with code on some accounts
    for f, name in (('gemini/app-skill.md', 'SKILL.md'), ('assets/icons-sheet.png', 'icons-sheet.png'), ('assets/ref-lens.jpg', 'ref-lens.jpg')): z.write(os.path.join(R, f), name)
print(out)
