# Titlul proiectului dumneavoastră

**Autor:** Prenume Nume  
**Depozit de cod:** `https://github.com/<utilizator>/<proiect>`  
**Aplicație demonstrativă (opțional, extensie):** `https://huggingface.co/spaces/<utilizator>/<proiect>`

> Șablon pentru raportul final al proiectului individual (**P3**, 3–4 pagini exportate în PDF, format de articol). Înlocuiți textele dintre paranteze drepte cu conținutul proiectului dumneavoastră și ștergeți această notă înainte de predare.

---

## 1. Problema și miza

[Descrieți în 4–5 rânduri problema rezolvată: ce primește modelul ca intrare, ce întoarce ca ieșire, în ce context real ar fi folosit și care este costul unei greșeli tipice.]

---

## 2. Datele și licența

- **Sursa și licența:** [Numele setului de date, link, licența (de exemplu CC BY 4.0, MIT, CC BY-NC-SA 4.0).]
- **Volumul și structura:** [Număr total de exemple, tipul datelor (imagini, text, serii de timp, tabel), numărul de clase sau intervalul valorilor țintă, echilibrul claselor.]
- **Protecția datelor:** [Confirmați că datele sunt publice ori anonimizate și nu conțin date personale identificabile; dacă ați curățat ori anonimizat câmpuri, descrieți cum.]

---

## 3. Împărțirea datelor, metrica și referința

- **Împărțirea:** [Antrenare / validare / test, cu dimensiunile exacte și modul de împărțire (stratificat, cronologic sau pe grupuri), explicând cum ați evitat scurgerile de informație. Testul a fost păstrat neatins până la evaluarea finală.]
- **Metrica principală:** [Acuratețe, F1 macro, MAE, RMSE etc., și motivul alegerii ei pentru distribuția datelor dumneavoastră.]
- **Referința simplă (din P1/P2):** [Modelul simplu de comparație (clasa cea mai frecventă, referința naivă, regresia liniară sau sacul de cuvinte) evaluat pe exact aceeași împărțire și cu aceeași metrică.]

---

## 4. Modelele și reproductibilitatea

- **Modele comparate:** [Descrieți pe scurt arhitecturile sau modelele preantrenate încercate, ce ați înghețat ori reglat fin și hiperparametrii principali (rata de învățare, dimensiunea lotului, numărul de epoci).]
- **Reproductibilitatea:** [Comanda exactă de rulare `python train.py --samanta 0 ...`, fișierul `requirements.txt` cu versiunile fixate, durata medie de antrenare și tipul dispozitivului (CPU sau GPU). Confirmați că două rulări cu aceeași sămânță dau aceleași cifre.]

---

## 5. Rezultate

Tabelul de mai jos raportează rezultatele pe validare pentru toate variantele comparate (cu cel puțin două semințe pentru modelul ales), urmate de evaluarea unică pe setul de test.

| Model | Sămânța | Validare ([metrica]) | Test ([metrica]) | Durată / mărime |
| --- | :---: | :---: | :---: | :---: |
| Referință simplă | – | [val] | [val] | [durată / MB] |
| Modelul 1 ([nume]) | 0 | [val] | – | [durată / MB] |
| Modelul 1 ([nume]) | 1 | [val] | – | [durată / MB] |
| Modelul ales ([nume]) | 0 | [val] | [val] | [durată / MB] |
| Modelul ales ([nume]) | 1 | [val] | – | [durată / MB] |

[Adăugați 1–2 figuri lizibile: curba de învățare sau comparația pe validare și matricea de confuzie ori distribuția erorilor pe test, cu unități și sursa clară. Comentați în 4–6 rânduri câștigul real față de referință pus lângă variația dintre semințe.]

---

## 6. Analiza erorilor

- **Exemple concrete greșite:** [Arătați 3–5 cazuri reale din validare sau test pe care modelul le-a greșit, cu eticheta reală, predicția modelului și probabilitatea asociată.]
- **Unde greșește mai des modelul (grupuri sau cazuri-limită):** [Măsurați performanța pe cel puțin două subgrupuri, clase sau regimuri de date (de exemplu clase minoritare, texte scurte față de texte lungi, perioade diferite, surse diferite) și arătați unde scade performanța cel mai mult.]
- **Ipoteze și explicații:** [Ce indicii arată analiza (de exemplu prin ocluzie, coeficienți, Grad-CAM sau inspecția manuală) despre motivul greșelilor?]

---

## 7. Limite și folosire responsabilă

- **Ce lipsește din date:** [Ce grupuri, situații, domenii sau tipuri de intrări nu sunt acoperite de setul de date folosit?]
- **Scurtături și riscuri posibile:** [Ce asocieri nedorite ori indicii false din date ar putea afecta modelul dacă este mutat pe date noi?]
- **Condiții de utilizare:** [Pentru ce scop este potrivit prototipul și în ce situații nu ar trebui folosit fără verificare umană? Cum ar trebui monitorizat în practică?]

---

## 8. Declarația privind utilizarea asistenților AI

[Specificați instrumentul utilizat (dacă este cazul), pentru ce etape a fost folosit (de exemplu depanare, restructurare de script, formulare) și cum ați verificat codul și cifrele raportate. Dacă nu ați folosit asistenți AI, scrieți: „Nu am folosit asistenți AI.”]

---

## 9. Bibliografie

1. [Referința setului de date.]
2. [Referința modelului preantrenat sau a lucrării principale, dacă este cazul.]
3. [Documentația bibliotecilor esențiale folosite.]

---

## Listă scurtă de verificare înainte de predarea P3

- [ ] Depozitul conține `README.md`, `requirements.txt`, `train.py` și `predict.py`, fără fișiere mari de date sau ponderi și fără chei de acces (2 puncte).
- [ ] `train.py` rulează de două ori cu aceeași sămânță cu aceleași cifre și a fost testat și cu o a doua sămânță.
- [ ] Raportul are 3–4 pagini PDF și include referința, rezultatele cu două semințe, analiza erorilor pe cel puțin un grup sau caz-limită, secțiunea „Limite și folosire responsabilă” și declarația AI (3 puncte).
- [ ] Modelul ales este comparat onest cu referința P1 pe aceeași împărțire (1 punct).
- [ ] Videoul de prezentare (4 minute) arată rularea, cifrele și o eroare concretă (1 punct).
- [ ] Puteți explica fiecare parte a propriului cod la discuția de la laboratorul 14 (3 puncte).
- [ ] Opțional, extensie: aplicația demonstrativă `app.py` (până la 1 punct suplimentar, fără a depăși 10).
