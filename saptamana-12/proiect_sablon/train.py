# -*- coding: utf-8 -*-
"""Script de antrenare reproductibil (șablon pentru proiectul IPAP).

Implicit rulează pe recenziile LaRoSeDa (sacul de cuvinte și regresia logistică).
Pentru proiectul dumneavoastră, înlocuiți funcțiile `incarca_date` și `construieste_model`.
Rulare:
    python train.py --samanta 0 --recenzii 2000 --iesire rezultate_s0.json
"""
import argparse
import hashlib
import json
import os
import pathlib
import random
import urllib.request

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

URL_DATE = (
    "https://raw.githubusercontent.com/ancatache/LaRoSeDa/"
    "main/data_splitted/laroseda_train.json"
)


def fixeaza_samanta(samanta: int) -> None:
    random.seed(samanta)
    np.random.seed(samanta)


def incarca_date(cale_cache: pathlib.Path):
    """Descarcă și împarte determinist datele (împărțirea rămâne fixă între semințe)."""
    if not cale_cache.exists():
        urllib.request.urlretrieve(URL_DATE, cale_cache)
    with cale_cache.open(encoding="utf-8") as f:
        recenzii = json.load(f)["reviews"]
    texte = [r["title"] + ". " + r["content"] for r in recenzii]
    etichete = [int(int(r["starRating"]) >= 4) for r in recenzii]
    idx = np.random.default_rng(0).permutation(len(texte))
    iv, ia = idx[:1500], idx[1500:]
    return texte, etichete, ia, iv


def construieste_model():
    """Întoarce un pipeline care include preprocesarea și modelul (salvate împreună)."""
    return make_pipeline(
        TfidfVectorizer(min_df=2, ngram_range=(1, 2), sublinear_tf=True),
        LogisticRegression(max_iter=2000),
    )


def amprenta_fisier(cale: pathlib.Path) -> str:
    return hashlib.sha256(cale.read_bytes()).hexdigest()[:12]


def main() -> None:
    parser = argparse.ArgumentParser(description="Antrenare reproductibilă pentru proiectul IPAP.")
    parser.add_argument("--samanta", type=int, default=0, help="Sămânța pentru reproductibilitate.")
    parser.add_argument("--recenzii", type=int, default=2000, help="Numărul de exemple de antrenare.")
    parser.add_argument("--model", default="model_salvat.joblib", help="Fișierul unde se salvează modelul.")
    parser.add_argument("--iesire", default="rezultate.json", help="Fișierul JSON cu metricile.")
    args = parser.parse_args()

    fixeaza_samanta(args.samanta)
    texte, etichete, ia, iv = incarca_date(pathlib.Path("laroseda_train.json"))

    rng = np.random.default_rng(args.samanta)
    n = min(args.recenzii, len(ia))
    sub = rng.permutation(ia)[:n]
    x_ant = [texte[i] for i in sub]
    y_ant = [etichete[i] for i in sub]
    x_val = [texte[i] for i in iv]
    y_val = [etichete[i] for i in iv]

    model = construieste_model()
    model.fit(x_ant, y_ant)
    pred_val = model.predict(x_val)
    acc_val = float(np.mean(pred_val == np.array(y_val)))

    cale_model = pathlib.Path(args.model)
    joblib.dump(model, cale_model)
    amprenta = amprenta_fisier(cale_model)

    # Verificarea reîncărcării: modelul reîncărcat trebuie să dea exact aceleași ieșiri
    model_reincarcat = joblib.load(cale_model)
    p_orig = model.predict_proba(x_val[:10])
    p_nou = model_reincarcat.predict_proba(x_val[:10])
    assert np.allclose(p_orig, p_nou), "Modelul reîncărcat nu dă aceleași probabilități."

    rez = {
        "samanta": args.samanta,
        "exemple_antrenare": n,
        "exemple_validare": len(x_val),
        "acuratete_validare": round(acc_val, 4),
        "fisier_model": str(cale_model),
        "marime_mb": round(cale_model.stat().st_size / 1e6, 2),
        "amprenta_sha256": amprenta,
        "reincarcat_identic": True,
    }
    pathlib.Path(args.iesire).write_text(
        json.dumps(rez, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"sămânța {args.samanta} | validare {acc_val:.1%} | "
        f"model {cale_model.name} ({rez['marime_mb']} MB, sha256 {amprenta})"
    )


if __name__ == "__main__":
    main()
