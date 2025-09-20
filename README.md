# Elections Scraper

---

## O projektu

Tento program slouží ke stažení a zpracování výsledků voleb do Poslanecké sněmovny ČR 2017 pro vybraný územní celek.  
Program stahuje data jednotlivých obcí vybraného územního celku, zpracuje je a uloží do souboru ve formátu CSV, který lze otevřít například v Excelu.

Každý řádek v souboru odpovídá jedné obci a obsahuje:
- kód obce
- název obce
- počet voličů v seznamu
- počet vydaných obálek
- počet platných hlasů
- počet hlasů pro jednotlivé kandidující strany

---

## Co je potřeba

1. Mít nainstalovaný Python 3 (doporučuji verzi 3.6 nebo novější).
2. Nainstalovat potřebné knihovny, které program používá:

### Použité knihovny

- `requests` – slouží ke stahování dat z internetu
- `beautifulsoup4` – slouží k procházení a zpracování HTML stránek

### Jak knihovny nainstalovat

V adresáři s programem je soubor `requirements.txt`, který obsahuje seznam potřebných knihoven.  
Pokud máte Python nainstalovaný, stačí spustit následující příkaz:
```
pip install -r requirements.txt
```

---

## Jak program spustit

Program se spouští pomocí dvou argumentů:

1. Odkaz na stránku s výsledky pro daný územní celek
2. Název souboru, kam se mají výsledky uložit

### Ukázka spuštění:
```
python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=13&xnumnuts=7202" vysledky_uherske_hradiste.csv
```

Výběr územního celku viz na tomto odkaze https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ -> nutno kliknout na výběr obec `X` => toto URL pak slouží jako argument pro správné spuštění programu.

---

## Výstup

Výsledkem je soubor ve formátu CSV, který lze otevřít v Excelu nebo jiném tabulkovém editoru.  
První řádek obsahuje názvy sloupců, další řádky pak data za jednotlivé obce.

---

## Chybová hlášení

- pokud nejsou zadány oba argumenty, program vás upozorní a ukončí se
- pokud první údaj není webový odkaz, program vás upozorní a ukončí se

---

## Kontakt

V případě dotazů nebo problémů mě můžete kontaktovat na e-mailu: smetakmartin@seznam.cz
