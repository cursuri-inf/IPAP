# -*- coding: utf-8 -*-
"""Aplicație demonstrativă cu Gradio (extensie opțională pentru P3).

Modelul se încarcă o singură dată prin `predict.incarca_model()`, apoi fiecare
cerere a utilizatorului apelează doar funcția `clasifica`.
Rulare:
    python app.py
"""
import os
import gradio as gr
from predict import clasifica, incarca_model

os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"

incarca_model()

app = gr.Interface(
    fn=clasifica,
    inputs=gr.Textbox(label="Textul de analizat", lines=3, placeholder="Scrieți un text..."),
    outputs=gr.Label(label="Predicția modelului"),
    title="Aplicație demonstrativă IPAP",
    description="Introduceți un text pentru a vedea probabilitățile întoarse de modelul salvat.",
    examples=[
        ["Nu recomand, s-a stricat după două zile."],
        ["Produsul a venit repede și funcționează foarte bine."],
    ],
)

if __name__ == "__main__":
    app.launch()
