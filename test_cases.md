# Testovací případy – Task Manager

---

## TC01: Výběr platné možnosti z menu

**Popis:**  
Ověření, že volba čísla 1 v hlavním menu správně spustí funkci pridat_ukol

**Vstupní podmínky:**  
- Program zobrazuje hlavní menu.

**Kroky testu:**  
1. Spusťte program  
2. Ověřte, že se zobrazuje hlavní menu s nabídkou voleb (např. "1 - Přidat úkol", "2 - Zobrazit úkoly" atd.). 
3. Zadejte číslo 1 a potvrďte stisknutím klávesy Enter.

**Očekávaný výsledek:**  
Program spustí funkci `pridat_ukol()`.

**Skutečný výsledek:**  
Funkce `pridat_ukol()` byla spuštěna a program zobrazil výzvu k zadání nového úkolu

**Stav:** Pass  

**Poznámky:**  
Tento případ je důležitý, protože ověřuje základní navigaci z hlavního menu a funkčnost jedné z klíčových funkcí programu.

---

## TC-02 – Neplatná volba v menu

**Popis:**  
Ověření, že neplatná volba nezpůsobí pád programu.

**Vstupní podmínky:**  
- Program zobrazuje hlavní menu  

**Kroky testu:**  
1. Zadejte `9` a potvrďte Enter  

**Očekávaný výsledek:**  
Program vypíše upozornění na neplatnou volbu a znovu zobrazí menu.

**Skutečný výsledek:**  
Upozornění bylo vypsáno a menu se zobrazilo znovu.

**Stav:** Pass  

**Poznámky:**  
Důležité pro ošetření chybného vstupu uživatele.

---

## TC-03 – Ukončení programu

**Popis:**  
Ověření, že volba `4` ukončí program.

**Vstupní podmínky:**  
- Program zobrazuje hlavní menu  

**Kroky testu:**  
1. Zadejte `4` a potvrďte Enter  

**Očekávaný výsledek:**  
Program vypíše hlášku o ukončení a skončí.

**Skutečný výsledek:**  
Program se korektně ukončil.

**Stav:** Pass  

**Poznámky:**  
Korektní ukončení programu.

---

## TC-04 – Přidání úkolu s platnými údaji

**Popis:**  
Ověření, že úkol s platným názvem a popisem je uložen.

**Vstupní podmínky:**  
- Seznam `ukoly` je prázdný  

**Kroky testu:**  
1. Zvolte volbu `1`  
2. Zadejte název: `Nakoupit`  
3. Zadejte popis: `Koupit mléko`  

**Očekávaný výsledek:**  
Úkol je přidán do seznamu a zobrazí se potvrzení.

**Skutečný výsledek:**  
Úkol byl úspěšně přidán.

**Stav:** Pass  

**Poznámky:**  
Základní pozitivní scénář.

---

## TC-05 – Prázdný název úkolu

**Popis:**  
Ověření, že prázdný název není povolen.

**Vstupní podmínky:**  
- Seznam `ukoly` je prázdný  

**Kroky testu:**  
1. Zvolte volbu `1`  
2. Nechte název prázdný  
3. Zadejte popis  

**Očekávaný výsledek:**  
Program upozorní na prázdný vstup a vyžádá zadání znovu.

**Skutečný výsledek:**  
Upozornění bylo vypsáno a zadání se opakovalo.

**Stav:** Pass  

**Poznámky:**  
Validace vstupu.

---

## TC-06 – Prázdný popis úkolu

**Popis:**  
Ověření, že prázdný název není povolen.

**Vstupní podmínky:**  
- Seznam `ukoly` je prázdný  

**Kroky testu:**  
1. Zvolte volbu `1`  
2. Zadejte název
3. Nechte popis prázdný

**Očekávaný výsledek:**  
Program upozorní na prázdný vstup a vyžádá zadání znovu.

**Skutečný výsledek:**  
Upozornění bylo vypsáno a zadání se opakovalo.

**Stav:** Pass  

**Poznámky:**  
Validace vstupu.

---

## TC-07 – Přidání prvního úkolu

**Popis:**  
Ověření práce s prázdným seznamem.

**Vstupní podmínky:**  
- `ukoly = []`  

**Kroky testu:**  
1. Přidejte jeden platný úkol  

**Očekávaný výsledek:**  
Seznam obsahuje právě jeden úkol.

**Skutečný výsledek:**  
Úkol byl uložen jako první položka seznamu.

**Stav:** Pass  

**Poznámky:**  
Častý počáteční stav aplikace.

---

## TC-08 – Zobrazení prázdného seznamu

**Popis:**  
Ověření chování při prázdném seznamu úkolů.

**Vstupní podmínky:**  
- `ukoly = []`  

**Kroky testu:**  
1. Zvolte volbu `2`  

**Očekávaný výsledek:**  
Program vypíše informaci, že nejsou žádné úkoly.

**Skutečný výsledek:**  
Hláška byla zobrazena.

**Stav:** Pass  

**Poznámky:**  
Častý počáteční stav aplikace.

---

## TC-09 – Zobrazení seznamu úkolů

**Popis:**  
Ověření chování při prázdném seznamu úkolů.

**Vstupní podmínky:**  
- Byl přidán alespoň 1 úkol 

**Kroky testu:**  
1. Zvolte volbu `2`  

**Očekávaný výsledek:**  
Program vypíše seznam všech přidaných úkolů.

**Skutečný výsledek:**  
Seznam úkolů byl zobrazen.

**Stav:** Pass  

**Poznámky:**  
Důležité pro uživatele.

---

## TC-10 – Odstranění úkolu z prázdného seznamu

**Popis:**  
Ověření, že je vypsána hláška, že je seznam prázdný.

**Vstupní podmínky:**  
- `ukoly = []`

**Kroky testu:**  
1. Zvolte volbu `3`  

**Očekávaný výsledek:**  
Je vypsána hláška, že seznam je prázdný a návrat do hlavní nabídky

**Skutečný výsledek:**  
Byla vypsána hláška a návrat do hlavní nabídky

**Stav:** Pass  

**Poznámky:**  
Častý počáteční stav aplikace.

---

## TC-11 – Odstranění úkolu - špatný vstup

**Popis:**  
Ověření, že program nespadne, pokud uživatel nezadá číslici

**Vstupní podmínky:**  
- `ukoly` obsahuje alespoň 1 úkol  

**Kroky testu:**  
1. Zvolte volbu `3`  
2. Zadejte `a`

**Očekávaný výsledek:**  
Je vypsána hláška, že vstup je neplatný a je požadován nový vstup.

**Skutečný výsledek:**  
Byla vypsána hláška o špatném vstupu a je požadován nový vstup.

**Stav:** Pass  

**Poznámky:**  
Ošetření chybového vstupu

---

## TC-12 – Odstranění neexistujícího úkolu

**Popis:**  
Ověření, že program nespadne, pokud uživatel chce odstranit neexistující úkol.

**Vstupní podmínky:**  
- `ukoly` obsahuje právě 1 úkol  

**Kroky testu:**  
1. Zvolte volbu `3`  
2. Zadejte `2`

**Očekávaný výsledek:**  
Je vypsána hláška, že daný úkol neexistuje a je požadován nový vstup.

**Skutečný výsledek:**  
Byla vypsána hláška, že daný úkol neexistuje a je požadován nový vstup.

**Stav:** Pass  

**Poznámky:**  
Ošetření chybového vstupu

---

## TC-13 – Odstranění existujícího úkolu

**Popis:**  
Ověření, že uživatel může odstranit existující úkol.

**Vstupní podmínky:**  
- `ukoly` obsahuje alespoň 1 úkol  

**Kroky testu:**  
1. Zvolte volbu `3`  
2. Zadejte číslo existujícího úkolu  

**Očekávaný výsledek:**  
Úkol je odstraněn a zobrazí se potvrzení.

**Skutečný výsledek:**  
Úkol byl odstraněn.

**Stav:** Pass  

**Poznámky:**  
Základní funkčnost mazání.