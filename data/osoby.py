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
    5: dict(n="Jaroslava Kerlesová", y="* 1941", st="fam", f=["* 1941"],
            note="Žijící – údaje jen základní."),
    6: dict(n="Vojtěch Dukony", y="* 1941–† asi 2020", st="fam", f=["* 1941", "† asi 2020"],
            note="Žil 1941 až asi 2020. Místo narození neznámé, pravopis příjmení ověřit."),
    7: dict(n="Jarmila Zajíčková", y="*", st="fam", f=[],
            note="Žijící – údaje jen základní. Rok narození neznámý."),
    8: dict(n="Bohuslav Klíma", y="* 1903", st="doc", f=["* 2. 1. 1903 Plzeň, Rokycanova 11", "disponent", "× 14. 8. 1937 Počaply, Antonie Zálomová"],
            r=["plzen_krest_bohuslav_klima_1903", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
            note="Křest 13. 1. 1903 v Plzni; poznámka o sňatku potvrzuje totožnost. Později bydlel v Popovicích čp. 41. Úmrtí neznámé."),
    9: dict(n="Antonie Zálomová", y="* 1909", st="doc", f=["* 23. 11. 1909 Trubín čp. 1", "× 14. 8. 1937 Počaply, Bohuslav Klíma"],
            r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
            note="Při sňatku bydlela v Králově Dvoře čp. 153. Úmrtí neznámé."),
    10: dict(n="František Kerles", y="* 1907", st="fam", f=["* 7. 8. 1907"],
             note="Otec Jaroslavy Kerlesové, syn Anny Kerlesové a Františka Kerlese. Místo narození neznámé, úmrtí neznámé."),
    11: dict(n="Antonie Rešlová", y="* 1906", st="fam", f=["* 6. 6. 1906"],
             note="Matka Jaroslavy Kerlesové, dcera Václava Rešla a Anny Rešlové. Příjmení Anny za svobodna není známe. Místo narození neznámé, úmrtí neznámé."),
    12: dict(n="otec Vojtěcha Dukonyho", y="", st="unk", f=[],
             note="Rodina neví nic; podle rodiny pocházel Vojtěch Dukony ze Slovenska."),
    13: dict(n="matka Vojtěcha Dukonyho", y="", st="unk", f=[],
             note="Rodina neví nic; Vojtěch Dukony pocházel podle rodiny ze Slovenska."),
    14: dict(n="Zdeněk Miroslav Zajíček", y="* 1909", st="doc", f=["* 29. 1. 1909 Měňany čp. 34", "× 7. 10. 1945 Hostomice, Jarmila Šináglová"],
             r=["liten_krest_zdenek_zajicek_1909"],
             note="Otec Jarmily podle rodiny. Spojení podporuje shoda roku narození a jména manželky v okrajové poznámce křtu. Úmrtí neznámé."),
    15: dict(n="Jarmila Šináglová", y="* 1924", st="fam", f=["* 1924"],
             note="Matka Jarmily Zajíčkové, rozená Šináglová (pravopis ověřit). Rodina uvádí „Všeradice“ – nejspíš místo původu, upřesnit. Úmrtí neznámé."),
    16: dict(n="Václav Klíma", y="", st="doc", f=["officiál Československých státních drah (ČSD)", "bydliště Popovice čp. 41"],
             r=["plzen_krest_bohuslav_klima_1903", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Otec Bohuslava Klímy; při jeho narození konduktér c. k. státní dráhy v Plzni. Syn Josefa Klímy a Kateřiny rozené Kinkorové (čtení příjmení ověřit). V zápisu o sňatku 1937 je před jeho jménem značka † (čtení nejisté)."),
    17: dict(n="Anna Krejčová", y="", st="doc", f=["z Popovic"],
             r=["plzen_krest_bohuslav_klima_1903", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Matka Bohuslava Klímy; dcera Františka Krejčího a Anny rozené Jedličkové z Popovic. Rodina opravila dřívější údaj Krejčíková na Krejčová."),
    18: dict(n="František Zálom", y="* 1880", st="doc", f=["* 1. 12. 1880 Olešná čp. 62 (?)", "hutní tesař", "× květen 1905 (?), Růžena Knorová"],
             r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Otec Antonie Zálomové. Rodem z Olešné čp. 62 (okr. Rokycany), v roce 1909 v Trubíně čp. 1, 1937 v Králově Dvoře čp. 153. Povolání: 1909 hutní tesař, 1937 čteno „kolář“ (?). Datum narození a sňatku z okrajových poznámek křestního zápisu – čtení nejisté."),
    19: dict(n="Růžena Knorová", y="* 1881", st="doc", f=["* 12. 3. 1881 Bělč čp. 15 (?)", "× květen 1905 (?), František Zálom"],
             r=["pocaply_krest_antonie_zalomova_1909", "pocaply_snatek_bohuslav_klima_antonie_zalomova_1937"],
             note="Matka Antonie Zálomové; roz. Knorová z Bělče čp. 15 (hejtmanství Rakovník). Místo narození odvozeno z bydliště rodičů, přímo zapsané není."),
    20: dict(n="František Kerles", y="", st="fam", f=[],
             note="Otec Františka Kerlese (* 1907), manžel Anny Kerlesové."),
    21: dict(n="Anna Kerlesová", y="", st="fam", f=[],
             note="Matka Františka Kerlese (* 1907), manželka Františka Kerlese."),
    22: dict(n="Václav Rešl", y="", st="fam", f=[],
             note="Otec Antonie Rešlové (* 1906)."),
    23: dict(n="Anna Rešlová", y="", st="fam", f=[],
             note="Matka Antonie Rešlové (* 1906). Její příjmení za svobodna není známe."),
    28: dict(n="Vilém Zajíček", y="* 1872", st="doc", f=["* 28. 4. 1872 Měňany čp. 34", "mlynář"],
             r=["liten_krest_zdenek_zajicek_1909", "liten_krest_vilem_zajicek_1872"],
             note="Otec Zdeňka Miroslava. V roce 1909 mlynář v Měňanech čp. 34."),
    29: dict(n="Aloisie Zykánová", y="", st="doc", f=["z Vinařic čp. 19"],
             r=["liten_krest_zdenek_zajicek_1909"],
             note="Matka Zdeňka Miroslava. Čtení jména a příjmení ověřit dalším zápisem."),
    32: dict(n="Josef Klíma", y="", st="doc", f=["domkář"],
             r=["plzen_krest_bohuslav_klima_1903"],
             note="Otec Václava Klímy; místo uvedené v zápisu o narození vnuka Bohuslava ještě ověřit."),
    33: dict(n="Kateřina Kinkorová (?)", y="", st="doc", f=[],
             r=["plzen_krest_bohuslav_klima_1903"],
             note="Matka Václava Klímy; při narození vnuka Bohuslava uvedena jako zemřelá. Čtení rodného příjmení ověřit."),
    34: dict(n="František Krejčí", y="", st="doc", f=["cihlář v Popovicích"],
             r=["plzen_krest_bohuslav_klima_1903"],
             note="Otec Anny Krejčové, dědeček Bohuslava Klímy."),
    35: dict(n="Anna Jedličková", y="", st="doc", f=["z Popovic"],
             r=["plzen_krest_bohuslav_klima_1903"],
             note="Matka Anny Krejčové, babička Bohuslava Klímy."),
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
    56: dict(n="Ignác Zajíček", y="* 1847", st="doc", f=["* 12. 7. 1847 Měňany čp. 30 (?)", "mlynář", "× 18. 5. 1869 Měňany, Anna Zajíčková"],
             r=["liten_krest_vilem_zajicek_1872", "liten_snatek_ignac_zajicek_anna_zajickova_1869", "liten_krest_ignac_zajicek_1847"],
             note="Datum a rodiče u křtu odpovídají údajům ve sňatku. Křest uvádí čp. 30, pozdější zápisy čp. 34; ověřit rozdíl čísel a totožnost dalším pramenem."),
    57: dict(n="Anna Zajíčková", y="* 1852", st="doc", f=["* 17. 1. 1852", "× 18. 5. 1869 Měňany, Ignác Zajíček"],
             r=["liten_krest_vilem_zajicek_1872", "liten_snatek_ignac_zajicek_anna_zajickova_1869"],
             note="Datum narození podle zápisu o sňatku, její křest zatím nevyhledán."),
    58: dict(n="Josef Zykán", y="", st="doc", f=["rolník ve Vinařicích čp. 19"],
             r=["liten_krest_zdenek_zajicek_1909"], note="Otec Aloisie; příjmení ověřit dalším zápisem."),
    59: dict(n="Ludmila Novotná", y="", st="doc", f=["z Malé Chraštice čp. 9 (?)"],
             r=["liten_krest_zdenek_zajicek_1909"], note="Matka Aloisie; čtení příjmení a místa ověřit."),
    112: dict(n="Václav Zajíček", y="", st="doc", f=["mlynář v Měňanech čp. 34"],
              r=["liten_krest_vilem_zajicek_1872", "liten_snatek_ignac_zajicek_anna_zajickova_1869"], note="Otec Ignáce; při Vilémově křtu 1872 již označen jako zemřelý."),
    113: dict(n="Anna Vojtěchová", y="", st="doc", f=["z Hobšovic čp. 16"],
              r=["liten_snatek_ignac_zajicek_anna_zajickova_1869", "liten_krest_vilem_zajicek_1872"], note="Matka Ignáce."),
    114: dict(n="František Zajíček", y="", st="doc", f=["rolník v Měňanech čp. 14"],
              r=["liten_snatek_ignac_zajicek_anna_zajickova_1869", "liten_krest_vilem_zajicek_1872"], note="Otec Anny Zajíčkové."),
    115: dict(n="Marie Veselá", y="", st="doc", f=["z Měňan čp. 14"],
              r=["liten_snatek_ignac_zajicek_anna_zajickova_1869", "liten_krest_vilem_zajicek_1872"], note="Matka Anny Zajíčkové."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    8: ("Klímové", "Bohuslav Klíma se narodil 1903 v Plzni v rodině železničního úředníka Václava Klímy; později rodina žila v Popovicích u Králova Dvora."),
    9: ("Zálomové", "Antonie Zálomová z Trubína a Králova Dvora; její otec František pocházel z Olešné u Rokycan, matka Růžena z Bělče u Rakovníka."),
    14: ("Zajíčkovi", "Zdeněk Miroslav Zajíček se narodil v Měňanech v mlynářské rodině; jeho otec Vilém a děd Ignác byli mlynáři."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
    ("Kde a kdy se vzali František Kerles a Antonie Rešlová (rodiče Jaroslavy)?", "Otevřené: v rejstříku sňatků farnosti Počaply 1909–1949 (písmeno K) nenalezeni, sňatek tedy nebyl v Počaplech. Stopa: Kerlesové i Rešlové jsou ze Suchomast u Hořovic (1923 se v Počaplech oženil vdovec František Kerles ze Suchomast s Marií Kontovou rozenou Rešlovou ze Suchomast – příbuzenství s naší rodinou nepotvrzeno). Zkusit Suchomasty/Hořovice; v Popovicích se 1934 a 1936 oženili i Miroslav a Jiří Kerlesovi."),
    ("Jaký je vztah Dominika Salemana (svědek 1937) k rodině?", "Otevřené: svědek na svatbě Bohuslava Klímy, vlakvedoucí v. v. v Plzni; čtení příjmení nejisté."),
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
