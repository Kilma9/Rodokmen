# Projekt rodokmenu

Tohle je projekt rodokmenu vedený skillem **rodokmen**. Na začátku každé konverzace:
1. Načti skill `rodokmen` (pokud ještě není načtený).
2. Přečti `data/STAV.md` – stav, pravidla a co je rozpracované – a konec `data/research_log.md`.
3. Pokračuj tam, kde se skončilo. Komunikuj česky, stručně a srozumitelně pro člověka bez zkušeností s genealogií a programováním.
4. Síť na weby archivů jen přes brzdu `tools/slusne.py` (vlastní skripty, curl), i v zadání pomocníků – viz skill, „Šetrně k archivům“.
5. Co by šlo ve skillu zlepšit (chyby nástrojů, nové archivy, nápady), zapisuj do `poznamky_pro_skill.md` – viz skill, sekce „Poznámky pro správce skillu“.

## Windows (tento počítač)
- Python: `python3` je nefunkční alias. Používej `& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -I -X utf8` místo `python3 -I`.
- ImageMagick jen jako `magick`, nikdy `convert`. Node (`C:\Program Files\nodejs`) a ImageMagick jsou v PATH až po restartu terminálu.
- Skripty `.sh` přes Git Bash (`bash tools/…`). Delší skripty zapisuj do souboru v `pracovni/`, ne heredoc.
- Prohlížeč pro archivy (SOA Praha, MZA…): ve VS Code jsou vestavěné nástroje integrovaného prohlížeče (otevřít stránku, snímek stránky, Playwright kód); doplněk `claude plugin install playwright` tu není potřeba. Pravidla brzdy platí i tady: mezi dvěma stránkami archivu aspoň 10 s.
