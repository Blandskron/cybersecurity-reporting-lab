#!/usr/bin/env python3

import re, sys, json, argparse, pathlib, textwrap

PASSIVE_PATTERNS = [
    r"\bse procedi[oó] a\b",
    r"\bcon el prop[oó]sito de\b",
    r"\bse logr[oó]\b",
]
VAGUE_WORDS = [
    "algo", "posible", "eventual", "irregular", "podría", "quizás"
]
ACTIVE_VERBS = [
    "identificó", "detectó", "analizó", "verificó", "validó", "corrigió"
]
REQUIRED_SECTIONS = [
    "título del hallazgo", "resumen técnico", "evidencia técnica", "impacto potencial", "recomendación técnica"
]
TRACEABILITY_HINTS = [
    r"\bresponsable\b", r"\bfecha\b", r"\bplazo\b", r"\bprioridad\b", r"\braci\b"
]

def score_text(text:str):
    text_lower = text.lower()

    # secciones
    sections_present = {sec: (sec in text_lower) for sec in REQUIRED_SECTIONS}
    section_coverage = sum(sections_present.values()) / len(REQUIRED_SECTIONS)

    # vaguedad y pasiva
    vague_hits = sum(text_lower.count(w) for w in VAGUE_WORDS)
    passive_hits = sum(len(re.findall(p, text_lower)) for p in PASSIVE_PATTERNS)

    # verbos activos
    active_hits = sum(text_lower.count(w) for w in ACTIVE_VERBS)

    # trazabilidad
    traceability_hits = sum(len(re.findall(p, text_lower)) for p in TRACEABILITY_HINTS)

    # KPIs
    kpi_hits = len(re.findall(r"\b%|\bporcentaje|\btasa|\bindicador|\bmetric", text_lower))

    # heurística simple de puntaje
    score = 0
    score += section_coverage * 40  # 40%
    score += min(active_hits, 10) * 2  # 20% máx
    score += min(traceability_hits, 10) * 2  # 20% máx
    score += min(kpi_hits, 5) * 4  # 20% máx
    # penalizaciones
    score -= min(vague_hits, 10) * 1.5
    score -= min(passive_hits, 10) * 1.5
    score = max(0, min(100, round(score, 1)))

    return {
        "score": score,
        "sections_present": sections_present,
        "vague_hits": vague_hits,
        "passive_hits": passive_hits,
        "active_hits": active_hits,
        "traceability_hits": traceability_hits,
        "kpi_hits": kpi_hits,
        "notes": [
            "Evita vaguedad y voz pasiva",
            "Usa verbos activos y términos técnicos precisos",
            "Incluye responsables, plazos y prioridades",
            "Incluye indicadores medibles de efectividad"
        ]
    }

def main():
    ap = argparse.ArgumentParser(description="Verificador de calidad de informe técnico (heurístico)")
    ap.add_argument("file", help="Ruta del informe en .md o .txt")
    args = ap.parse_args()

    text = pathlib.Path(args.file).read_text(encoding="utf-8")
    result = score_text(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
