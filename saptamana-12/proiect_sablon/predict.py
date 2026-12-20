# -*- coding: utf-8 -*-
"""Încărcarea modelului salvat o singură dată și funcția de predicție (șablon IPAP).

Rulare din linia de comandă:
    python predict.py "Produsul a venit repede și funcționează foarte bine."
"""
import argparse
import pathlib
import joblib

CALE_IMPLICITA = pathlib.Path(__file__).resolve().parent / "model_salvat.joblib"
_MODEL = None


def incarca_model(cale: pathlib.Path = CALE_IMPLICITA):
    """Încarcă modelul o singură dată în memorie și îl păstrează pentru apelurile următoare."""
    global _MODEL
    if _MODEL is None:
        if not cale.exists():
            raise FileNotFoundError(
                f"Modelul {cale.name} nu există încă. Rulați întâi `python train.py`."
            )
        _MODEL = joblib.load(cale)
    return _MODEL


def clasifica(text: str, cale: pathlib.Path = CALE_IMPLICITA) -> dict:
    """Primește un text și întoarce probabilitățile celor două clase."""
    if not text or not text.strip():
        return {"negativă": 0.0, "pozitivă": 0.0}
    model = incarca_model(cale)
    p = model.predict_proba([text])[0]
    return {"negativă": float(p[0]), "pozitivă": float(p[1])}


def main() -> None:
    parser = argparse.ArgumentParser(description="Predicție cu modelul salvat.")
    parser.add_argument("text", help="Textul de clasificat.")
    parser.add_argument("--model", default=str(CALE_IMPLICITA), help="Calea modelului salvat.")
    args = parser.parse_args()

    rez = clasifica(args.text, pathlib.Path(args.model))
    eticheta = max(rez, key=rez.get)
    print(f"eticheta: {eticheta} (negativă {rez['negativă']:.1%}, pozitivă {rez['pozitivă']:.1%})")


if __name__ == "__main__":
    main()
