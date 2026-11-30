"""Búsqueda de literatura en la ACL Anthology por palabras clave.

Adaptado del notebook de Valentin (https://github.com/valbarriere/ACL_anthology).
Requiere Python >= 3.10 y `pip install acl-anthology pandas`.
La primera ejecución descarga los metadatos de la Anthology (~2 min).

    python buscar_acl_anthology.py
"""
import re
from pathlib import Path

import pandas as pd
from acl_anthology import Anthology

DESDE = 2019
SALIDA = Path(__file__).parent / "acl_anthology_resultados.csv"

TEMAS = {
    "schwartz_values": r"\bhuman values?\b|\bschwartz\b|\bvalue detection\b|\bvalueeval\b|\bvaluesml\b",
    "moral_foundations": r"\bmoral foundations?\b|\bmoral (?:rhetoric|framing|values)\b|\bmfrc\b|\bmftc\b|\bmoral sentiment",
    "stance_political": r"\bstance\b.*\b(?:parliament\w*|politic\w*|debates?|legislat\w*)\b|\b(?:parliament\w*|politic\w*|debates?|legislat\w*)\b.*\bstance\b",
    "argument_political": r"\bargument\w*\b.*\b(?:parliament\w*|politic\w*|debates?)\b|\b(?:parliament\w*|politic\w*)\b.*\bargument\w*",
    "manifesto_parliament": r"\bmanifestos?\b|\bparliament\w*\b|\blegislat\w*\b|\broll[- ]call\b|\bvoting\b",
    "multimodal_emotion_political": r"\b(?:multimodal|audio[- ]?visual|speech)\b.*\bemotion\w*\b.*\b(?:politic\w*|debates?|parliament\w*|television|tv)\b",
}
FRANCES = re.compile(r"\bfrench\b|\bfrance\b|\bfrançais", re.I)
MULTILINGUE = re.compile(r"\bmultilingual\b|\bcross-?lingual\b|\bnon-english\b", re.I)
RUIDO = re.compile(r"\balign|preference optimization|reward model|jailbreak|safety|steer", re.I)
CONFERENCIAS = ["acl-", "emnlp", "naacl", "eacl", "coling", "lrec", "findings", "tacl", "cl-", "aacl", "ijcnlp"]
PATRONES = {k: re.compile(v, re.I | re.S) for k, v in TEMAS.items()}

filas = []
for p in Anthology.from_repo().papers():
    try:
        anio = int(p.year)
    except (TypeError, ValueError):
        continue
    titulo, resumen = str(p.title), str(p.abstract or "")
    texto = f"{titulo} {resumen}"
    temas = [k for k, pat in PATRONES.items() if pat.search(texto)]
    if anio < DESDE or not temas or RUIDO.search(titulo):
        continue
    eventos = [e.id for e in p.get_events()]
    filas.append({
        "id": p.full_id,
        "year": anio,
        "title": titulo,
        "topics": ";".join(temas),
        "french": bool(FRANCES.search(texto)),
        "multilingual": bool(MULTILINGUE.search(texto)),
        "workshop": any(e.startswith("ws-") for e in eventos) or not any(c in p.full_id for c in CONFERENCIAS),
        "url": f"https://aclanthology.org/{p.full_id}",
        "abstract": resumen,
    })

df = pd.DataFrame(filas).sort_values(["topics", "year"], ascending=[True, False])
df.to_csv(SALIDA, index=False)
for tema in TEMAS:
    sub = df[df.topics.str.contains(tema)]
    print(f"{tema:30s} n={len(sub):5d}  francés={sub.french.sum():3d}  multilingüe={sub.multilingual.sum():3d}")
