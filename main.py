"""
main.py: třetí projekt do Engeto Online Python Akademie

author: Martin Směták
email: smetakmartin@seznam.cz
"""

import sys
import csv
from requests import get
from bs4 import BeautifulSoup as bs

# Stáhne HTML stránku z dané URL
def ziskej_html_stranku(url):
    return get(url).text

# Vrátí parsovaný objekt z HTML
def parsuj_html(html):
    return bs(html, "html.parser")

# Najde všechny odkazy na obce daného územního celku
def najdi_odkazy_na_obce(rozdelene_html_uzemni_celek):
    odkazy_na_obce = []
    radky = rozdelene_html_uzemni_celek.find_all("td", class_="cislo")
    for radek in radky:
        hledana_cast_radku = radek.find("a")
        if hledana_cast_radku and "href" in hledana_cast_radku.attrs:
            odkaz_na_obec = "https://www.volby.cz/pls/ps2017nss/" + hledana_cast_radku["href"]
            odkazy_na_obce.append(odkaz_na_obec)
    return odkazy_na_obce

# Získá kód obce z jejího URL
def ziskej_kod_obce(url_obec):
    if "xobec=" in url_obec:
        kod_obce = url_obec.split("xobec=")[1].split("&")[0]
        return kod_obce
    return ""

# Získá názvy všech stran (pro hlavičku CSV)
def ziskej_nazvy_stran(url_obec):
    html_obec = ziskej_html_stranku(url_obec)
    rozdelene_html_obec = parsuj_html(html_obec)
    nazvy_stran = []
    for tabulka in rozdelene_html_obec.find_all("table", class_="table"):
        if "Strana" in tabulka.text:
            radky = tabulka.find_all("tr")[2:]
            for radek in radky:
                bunky = radek.find_all("td")
                if len(bunky) >= 2:
                    nazev = bunky[1].text.strip()
                    nazvy_stran.append(nazev)
    return nazvy_stran

# Najde počty hlasů pro strany
def najdi_pocty_hlasu(rozdelene_html_obec):
    hlasy_pro_strany = []
    for tabulka in rozdelene_html_obec.find_all("table", class_="table"):
        if "Strana" in tabulka.text:
            radky = tabulka.find_all("tr")
            for radek in radky:
                bunky = radek.find_all("td")
                if len(bunky) >= 3:
                    hlasy = bunky[2].text.replace("\xa0", "").strip()
                    hlasy_pro_strany.append(hlasy)
    return hlasy_pro_strany

# Získá všechna data z jedné obce (kód, název, statistiky, hlasy pro strany)
def ziskej_data_z_obce(url_obec):
    html_obec = ziskej_html_stranku(url_obec)
    rozdelene_html_obec = parsuj_html(html_obec)

    nazev_obce = rozdelene_html_obec.find("h3", string=lambda s: s and "Obec:" in s).text.split(":")[1].strip()
    kod_obce = ziskej_kod_obce(url_obec)

    statistiky = rozdelene_html_obec.find("table", id="ps311_t1").find_all("td", class_="cislo")
    volici = statistiky[3].text.replace("\xa0", "").strip()
    obalky = statistiky[4].text.replace("\xa0", "").strip()
    platne_hlasy = statistiky[7].text.replace("\xa0", "").strip()

    hlasy_pro_strany = najdi_pocty_hlasu(rozdelene_html_obec)

    return [kod_obce, nazev_obce, volici, obalky, platne_hlasy] + hlasy_pro_strany

# Uloží všechna data do CSV souboru
def uloz_do_csv(data, hlavicka, soubor):
    with open(soubor, mode="w", newline="", encoding="utf-8-sig") as f:
        zapisovac = csv.writer(f)
        zapisovac.writerow(hlavicka)
        for radek in data:
            zapisovac.writerow(radek)

# Hlavní funkce programu
def main():
    # Kontrola argumentů
    if len(sys.argv) != 3:
        print("Chyba: Zadejte 2 argumenty - URL a název výstupního souboru.")
        print("Ukázka: python main.py <URL> <vystup.csv>")
        return

    url_uzemni_celek = sys.argv[1]
    vystupni_soubor = sys.argv[2]

    if not url_uzemni_celek.startswith("http"):
        print("Chyba: První argument musí být platný URL odkaz.")
        return

    print(f"Scrapování dat z: {url_uzemni_celek}")

    html_uzemni_celek = ziskej_html_stranku(url_uzemni_celek)
    rozdelene_html_uzemni_celek = parsuj_html(html_uzemni_celek)
    odkazy_na_obce = najdi_odkazy_na_obce(rozdelene_html_uzemni_celek)

    print(f"Nalezeno {len(odkazy_na_obce)} obcí.")

    vsechna_data = []
    hlavicka = ["code", "location", "registered", "envelopes", "valid"]

    # Získání názvů stran z první obce (pro hlavičku CSV)
    if odkazy_na_obce:
        hlavicka += ziskej_nazvy_stran(odkazy_na_obce[0])

    # Projde všechny obce a uloží jejich data
    for odkaz_na_obec in odkazy_na_obce:
        print(f"Zpracovávám: {odkaz_na_obec}")
        data_obce = ziskej_data_z_obce(odkaz_na_obec)
        vsechna_data.append(data_obce)

    uloz_do_csv(vsechna_data, hlavicka, vystupni_soubor)
    
    print(f"Data uložena do {vystupni_soubor}")

if __name__ == "__main__":
    main()