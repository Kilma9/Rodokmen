# Přímí předci podle Kekulého čísel: 1 = výchozí osoba (ten, pro koho rodokmen děláme),
# otec osoby n má číslo 2n, matka 2n+1. Tedy 2 = otec, 3 = matka, 4–7 prarodiče, 8–15 pradědečci a prababičky…
#
# Každá osoba:  číslo: dict(n="Jméno Příjmení", y="1850–1910", st="doc", f=[...], r=[...], note="...")
#   n    jméno; ženy rodným příjmením („Anna Dvořáková“), u nejistého čtení otazník („Marie Špalková (?)“)
#   y    roky života pro přehledy: "* 1931" (žije / úmrtí neznámé), "1850–1910", "asi 1720–1785", "1680 – před 1740"
#   st   stav doložení:  doc  = doloženo matrikou (čteno přímo ze snímku)
#                        prob = pravděpodobné (shoda údajů, ale ne přímý doklad)
#                        fam  = údaj od rodiny / z rodinného dokumentu
#                        mh   = jen z cizího rodokmenu na internetu (MyHeritage, Geni…) – neověřeno
#                        unk  = neznámé (jen místo v rodokmenu)
#   f    fakta jako krátké věty: "* 12. 3. 1873 Hořice čp. 477", "kovář", "× 28. 1. 1897 Hořice, Anna Stejskalová", "† 14. 5. 1902"
#        (* narození, × sňatek, † úmrtí – podle těchto značek web pozná sňatky a místa pro mapu;
#        doplněk za místem vždy za čárkou: "× datum místo, partner", "† datum místo, příčina: cholera")
#   r    klíče zápisů z data/zaznamy.json, které osobu dokládají
#   note poznámka: proč je údaj nejistý, rozpory, odkud se vzal
#   sex  jen u osoby 1: "M" nebo "F" (u ostatních plyne z čísla)
# Žijící lidé: jen jméno a rok narození (soukromí), note="Žijící – údaje jen základní."
# Neznámý otec nemanželského dítěte: dict(n="otec neuveden", st="unk", f=[], note="…")

P = {
    1: dict(n="Jakub Klíma", y="* 1990", st="fam", sex="M", f=["* 1990 Beroun"],
            note="Výchozí osoba. Žijící – údaje jen základní."),
    2: dict(n="Martin Klíma", y="* 1964", st="fam", f=["* 1964 Beroun"],
            note="Žijící – údaje jen základní."),
    3: dict(n="Eva Dukonyová", y="* 1969", st="fam", f=["* 1969 Beroun"],
            note="Žijící – údaje jen základní. Pravopis rodného příjmení ověřit v matrice."),
    4: dict(n="Václav Klíma", y="1938–asi 2016", st="fam", f=["* 1938"],
            note="Úmrtí podle rodiny 2016 nebo 2017. Místo narození neznámé."),
    5: dict(n="Jaroslava Kerlesová", y="* asi 1944", st="fam", f=["* asi 1944"],
            note="Žijící – údaje jen základní. Rok narození podle rodiny přibližný."),
    6: dict(n="Vojtěch Dukony", y="† asi 2020", st="fam", f=[],
            note="Úmrtí podle rodiny asi 2020. Rok a místo narození neznámé, pravopis příjmení ověřit."),
    7: dict(n="Jarmila Zajíčková", y="*", st="fam", f=[],
            note="Žijící – údaje jen základní. Rok narození neznámý."),
    8: dict(n="Bohuslav Klíma", y="* 1903", st="doc", f=["* 2. 1. 1903 Plzeň, Rokycanova 11", "disponent", "× 14. 8. 1937 Počaply, Antonie Zálomová"],
            r=["pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
            note="Bydlel v Popovicích čp. 41. Datum narození podle křestního listu z Plzně citovaného v zápisu o sňatku (křest sám zatím nenalezen). Úmrtí neznámé."),
    9: dict(n="Antonie Zálomová", y="* 1909", st="doc", f=["* 23. 11. 1909 Trubín čp. 1", "× 14. 8. 1937 Počaply, Bohuslav Klíma"],
            r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
            note="Při sňatku bydlela v Králově Dvoře čp. 153. Úmrtí neznámé."),
    10: dict(n="František Kerles", y="* 1907", st="fam", f=["* 7. 8. 1907"],
             note="Otec Jaroslavy Kerlesové. Místo narození neznámé, úmrtí neznámé."),
    11: dict(n="Antonie Rešlová", y="* 1906", st="fam", f=["* 6. 6. 1906"],
             note="Matka Jaroslavy Kerlesové, za svobodna Rešlová. Místo narození neznámé, úmrtí neznámé."),
    12: dict(n="otec Vojtěcha Dukonyho", y="", st="unk", f=[],
             note="Rodina neví nic; podle rodiny pocházel Vojtěch Dukony ze Slovenska."),
    13: dict(n="matka Vojtěcha Dukonyho", y="", st="unk", f=[],
             note="Rodina neví nic; Vojtěch Dukony pocházel podle rodiny ze Slovenska."),
    14: dict(n="Zdeněk Zajíček", y="* 1909", st="fam", f=["* 1909"],
             note="Otec Jarmily Zajíčkové. Rodina uvádí „Zdeněk nebo Zdenek“ – pravopis jména ověřit. Místo narození a úmrtí neznámé."),
    15: dict(n="Jarmila Šináglová", y="* 1924", st="fam", f=["* 1924"],
             note="Matka Jarmily Zajíčkové, rozená Šináglová (pravopis ověřit). Rodina uvádí „Všeradice“ – nejspíš místo původu, upřesnit. Úmrtí neznámé."),
    16: dict(n="Václav Klíma", y="", st="doc", f=["officiál Československých státních drah (ČSD)", "bydliště Popovice čp. 41"],
             r=["pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Otec Bohuslava Klímy. V zápisu o sňatku 1937 je před jeho jménem značka † (čtení nejisté) – patrně už zemřel. Syn Bohuslav se narodil v Plzni, rodina se později usadila v Popovicích."),
    17: dict(n="Anna Krejčová", y="", st="doc", f=["z Popovic"],
             r=["pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Matka Bohuslava Klímy; roz. Krejčová z Popovic. Další údaje neznámé."),
    18: dict(n="František Zálom", y="* 1880", st="doc", f=["* 1. 12. 1880 Olešná čp. 62 (?)", "hutní tesař", "× květen 1905 (?), Růžena Knorová"],
             r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Otec Antonie Zálomové. Rodem z Olešné čp. 62 (okr. Rokycany), v roce 1909 v Trubíně čp. 1, 1937 v Králově Dvoře čp. 153. Povolání: 1909 hutní tesař, 1937 čteno „kolář“ (?). Datum narození a sňatku z okrajových poznámek křestního zápisu – čtení nejisté."),
    19: dict(n="Růžena Knorová", y="* 1881", st="doc", f=["* 12. 3. 1881 Bělč čp. 15 (?)", "× květen 1905 (?), František Zálom"],
             r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Matka Antonie Zálomové; roz. Knorová z Bělče čp. 15 (hejtmanství Rakovník). Místo narození odvozeno z bydliště rodičů, přímo zapsané není."),
    36: dict(n="Antonín Zálom", y="", st="doc", f=["kovář nebo kolář (čtení nejisté)", "Olešná čp. 62"],
             r=["pocaply_krest_antonie_zalomova_1909"],
             note="Otec Františka Zálomy, Olešná čp. 62 (okr. Rokycany)."),
    37: dict(n="Marie Stupková", y="", st="doc", f=["z Olešné čp. 23"],
             r=["pocaply_krest_antonie_zalomova_1909"],
             note="Matka Františka Zálomy."),
    38: dict(n="Antonín Knor", y="", st="doc", f=["skotak ve dvoře v Bělči čp. 15"],
             r=["pocaply_krest_antonie_zalomova_1909"],
             note="Otec Růženy Knorové (hejtmanství Rakovník)."),
    39: dict(n="Barbora Svobodová", y="", st="doc", f=["z Lubné čp. 15"],
             r=["pocaply_krest_antonie_zalomova_1909"],
             note="Matka Růženy Knorové; Lubná, hejtmanství Rakovník."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    8: ("Klímové", "Bohuslav Klíma se narodil 1903 v Plzni v rodině železničního úředníka Václava Klímy; později rodina žila v Popovicích u Králova Dvora."),
    9: ("Zálomové", "Antonie Zálomová z Trubína a Králova Dvora; její otec František pocházel z Olešné u Rokycan, matka Růžena z Bělče u Rakovníka."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
    ("Kde a kdy se vzali František Kerles a Antonie Rešlová (rodiče Jaroslavy)?", "Otevřené: v rejstříku sňatků farnosti Počaply 1928–1941 (písmeno K, snímek 17 – bez zápisu Kerles František) nenalezeni; v Popovicích se ale 1934 a 1936 oženili Miroslav a Jiří Kerlesovi (možná příbuzní, nepotvrzeno)."),
    ("Jaký je vztah Dominika Salemana (svědek 1937) k rodině?", "Otevřené: svědek na svatbě Bohuslava Klímy, vlakvedoucí v. v. v Plzni; čtení příjmení nejisté."),
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
