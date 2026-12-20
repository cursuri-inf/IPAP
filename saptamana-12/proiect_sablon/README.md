# Șablon de proiect IPAP (de la caiet la produs)

Acest folder arată structura minimă recomandată pentru livrabilul P3 al proiectului individual: cinci fișiere ușor de citit, de rulat și de verificat de către altcineva. Implicit, șablonul rulează pe recenziile LaRoSeDa (clasificare binară cu sacul de cuvinte), ca să puteți testa imediat pașii de la laboratorul 12 și să înlocuiți apoi funcțiile de date și model cu cele ale proiectului dumneavoastră.

## Problema și datele (de completat pentru proiectul dumneavoastră)

- **Problema:** ce prezice modelul, ce intră și ce iese.
- **Setul de date:** sursa, licența, numărul de exemple, împărțirea (antrenare, validare, test). Datele mari nu se urcă în depozit, ci se descarcă automat din script sau din celula de pornire.
- **Metrica și referința:** ce măsurați și care este cifra referinței pe validare.

## Instalare și rulare

```bash
pip install -r requirements.txt
python train.py --samanta 0 --iesire rezultate_s0.json
python train.py --samanta 0 --iesire rezultate_s0_bis.json
python train.py --samanta 1 --iesire rezultate_s1.json
python predict.py "Produsul a venit repede și funcționează foarte bine."
python app.py
```

Primele două rulări (cu aceeași sămânță `0`) trebuie să producă exact aceeași metrică și aceeași amprentă SHA-256 a modelului salvat. A treia rulare (`--samanta 1`) arată variația introdusă de sămânță.

## Rezultate (de completat pe validare și, o singură dată la final, pe test)

| Model | Sămânța | Validare | Amprenta modelului | Observații |
|---|---:|---:|---|---|
| Referința | 0 | … | … | de completat după rulare |
| Modelul principal (rularea 1) | 0 | … | … | de completat |
| Modelul principal (rularea 2) | 0 | … | … | identică cu rularea 1 |
| Modelul principal (altă sămânță) | 1 | … | … | diferența între semințe |

## Structura depozitului

- `README.md`: descrierea problemei, comanda exactă de rulare și tabelul rezultatelor.
- `requirements.txt`: versiunile exacte ale bibliotecilor folosite.
- `train.py`: scriptul de antrenare reproductibil, cu sămânța și hiperparametrii primiți ca argumente.
- `predict.py`: încărcarea modelului salvat o singură dată și funcția de predicție.
- `app.py`: aplicația demonstrativă cu Gradio (extensie opțională, rulabilă în Colab sau pe Hugging Face Spaces).

## Declarație AI

Completați aici instrumentul AI folosit, pentru ce l-ați folosit și ce ați verificat singuri, sau scrieți: „Nu am folosit asistenți AI.”
