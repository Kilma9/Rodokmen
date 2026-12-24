# Stav rodokmenu a pravidla práce

Tento soubor je vstupní bod. Po každém restartu (nová konverzace, zkrácený kontext) ho Claude čte jako první,
pak konec `research_log.md` a sekci „Rozpracováno“.

## Pro koho
- Výchozí osoba: Jakub Klíma, nar. 1990 v Berouně
- Kdo s Claudem pracuje a jak chce komunikovat: Jakub, česky, stručně

## Kde co je
| Soubor | Obsah |
|---|---|
| `data/osoby.py` | Přímí předci podle Kekulého čísla + rody, boční příbuzní, otevřené otázky, hypotézy. |
| `data/zaznamy.json` | Každý použitý zápis z matriky (klíč = název obrázku). |
| `data/svazky.json` | Matriční svazky (archiv, signatura, odkaz). |
| `data/prepisy.json` | Přepis originálu a český překlad každého zápisu. |
| `data/zvyrazneni.json` | Rámečky – které místo výřezu čteme. |
| `data/research_log.md` | Deník VŠECH hledání, i neúspěšných. |
| `data/udaje_od_rodiny.md` | Co řekla rodina, rodinné dokumenty. |
| `data/zajimavosti.md`, `data/pribeh.md` | Texty na web. |
| `data/archivni_dotazy.md` | Co by šlo zjistit jen v archivu. |
| `data/mista.json`, `data/dokumenty.json`, `data/web.json` | Mapa, rodinné fotky a dokumenty, nastavení webu. |
| `vyrezy/`, `zdroje/` | Výřezy zápisů pro web (1800 px) a v plném rozlišení. |
| `dokumenty/` | Rodinné dokumenty a fotky od uživatele (originály). |
| `pracovni/` | Pracovní soubory (stažené stránky, kontrolní obrázky) – nejdou na web. |
| `web/` | Rodinný web. `cd web && npm run nahled` (data + sestavení + náhled); po změně dat stačí `npm run data && npm run build`. |

## Pravidla
1. Než něco ohlásím jako nové, prohledám `osoby.py`, `zaznamy.json` a `research_log.md` (jméno, místo, rok).
2. Údaj je „doloženo“ (doc) jen tehdy, když jsem ho přečetl přímo na snímku. Čtení od pomocníků ověřím sám.
3. Každé hledání (i neúspěšné) zapíšu do `research_log.md`.
4. Nejistá čtení označím (?) – nic nedomýšlím.
5. Ke každému novému zápisu: výřez (`tools/vyrez.py`), rámeček (`tools/ramecek.py`) a přepis s překladem.
6. Po změně dat spustím `python3 -I tools/kontrola.py`.

## Rozpracováno (aktualizovat průběžně)
- Fáze 1 (rozhovor): zapsáno 7 osob (výchozí osoba, rodiče, prarodiče) + 8 pradědečků/prababiček z rodiny.
- Fáze 2 (matriky, SOA Praha eBadatelna, farnost Počaply u Berouna = Králův Dvůr, Popovice, Trubín): 2 doložené zápisy – sňatek 14. 8. 1937 Bohuslav Klíma × Antonie Zálomová (Počaply 27, snímek 203) a narození Antonie 23. 11. 1909 (Počaply 26, snímek 205). Doloženo celkem 10 předků (Klímové, Zálomové; prapředci Olešná u Rokycan, Bělč u Rakovníka, Lubná).
- Nový rozhovor od rodiny: Jaroslava Kerlesová se narodila 1941, Vojtěch Dukony 1941 (zemřel asi 2020). Anna Krejčová: babička opravila dřívější údaj Krejčíková; příjmení Krejčová odpovídá matrikálnímu zápisu. Antonie Rešlová (* 1906) je dcera Václava Rešla a Anny Rešlové (příjmení Anny za svobodna neznáme); František Kerles (* 1907) je syn Anny Kerlesové a Františka Kerlese.
- Narození Bohuslava Klímy nalezeno v Plzni 114, snímek 301, s. 293, č. 39; sňatková poznámka potvrzuje totožnost. Rodiče Anny Krejčové byli František Krejčí, cihlář v Popovicích, a Anna roz. Jedličková z Popovic. Rodiče Václava Klímy byli Josef Klíma a Kateřina roz. Kinkorová (čtení ověřit).
- Kandidát František Kerles ze Suchomast (* 6. 8. 1907) má v křestním zápisu poznámku o sňatku 5. 2. 1939 v Berouně s Annou (příjmení nejisté), nikoli s Antonií; identita zůstává neprokázaná. V zápisech narozených Borek 18, s. 57, mezi 30. 5. a 12. 6. 1906 není narození Antonie Rešlové (viz research_log č. 18–19).
- V Počaplech 26 v zápisech kolem rodinných dat narození Antonie a Františka a v rejstříku narození Zdice 21 pod R (1906) a K (1907) odpovídající jména nenalezena; rozsah a omezení viz research_log č. 20–21. Pro další hledání pomůže místo narození, místo nebo datum sňatku či rodinný doklad.
- Další krok: (1) hledat narození Anny Krejčové a sňatek jejích rodičů v Popovicích a sňatek Václava Klímy × Anny Krejčové; ověřit čtení původu Václava a jeho matky; (2) větev Zajíčků (Měňany, Všeradice) a Kerlesů: v Borek 18, snímek 83 (s. 75), zápis č. 28 je kandidát na Františka narozeného 6. 8. 1907, syna Františka Kerlese a Aloisie Velichové; liší se od rodinně uvedeného data 7. 8. i matky Anny, proto jej zatím nepřiřazovat. Narození Antonie Rešlové ani rodičů Václav Rešl + Anna Rešlová zatím nepotvrzeno v dílčích prohlídkách snímků 62 a 64; pokračovat v matrikách Suchomast a okolí (sňatek Františka Kerlese a Antonie Rešlové v rejstříku Počaply 30 není, viz research_log č. 10–11); (3) Bělč nemá souřadnice na mapě (OSM ji nenašlo).
- Prohlížeč: ve VS Code integrovaný prohlížeč (viz CLAUDE.md); snímky se ukládají přes `locator.screenshot({path})` na plátno s plným snímkem.
- Zajíčkovi: zapsány křty Zdeňka 1909 a Viléma 1872 a sňatek Ignáce a Anny 1869. Kandidátní Ignácův křest 1847 souhlasí datem a rodiči, ale uvádí Měňany čp. 30 místo čp. 34 v pozdějším zápisu. Ověřit číslo domu, přečíst jeho prarodiče a hledat sňatek Václava Zajíčka s Annou Vojtěchovou. Původ Aloisie Zykánové a čtení jmen jejích rodičů ověřit nezávislým zápisem.
