"""Refaz todas as metricas do Capitulo 4 a partir das saidas gravadas e compara com as versionadas.

Nao precisa de Rasa, Ollama nem GPU: usa as saidas brutas de results/execucoes/ (uma linha por
comando, com o registro produzido e a latencia medida) e recalcula metricas, divergencias e testes
estatisticos numa pasta temporaria, sem tocar em results/.

Uso (ambiente principal, depois de scripts/baixar_terceiros.sh):
    python scripts/reproduzir_metricas.py
"""

from __future__ import annotations

import json
import math
import os
import shutil
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TMP = Path(tempfile.mkdtemp(prefix="tcc_metricas_"))
shutil.copytree(RAIZ / "results" / "execucoes", TMP / "execucoes")
os.environ["TCC_DIR_RESULTADOS"] = str(TMP)  # antes de importar tcc.config

from tcc import run_experiment  # noqa: E402


def comparar(a, b, caminho="", tol=1e-9) -> list[str]:
    if isinstance(a, dict) and isinstance(b, dict):
        difs = [f"{caminho}/{k}: falta num dos lados" for k in set(a) ^ set(b)]
        for k in set(a) & set(b):
            difs += comparar(a[k], b[k], f"{caminho}/{k}", tol)
        return difs
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{caminho}: {len(a)} itens != {len(b)}"]
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in comparar(x, y, f"{caminho}[{i}]", tol)]
    if isinstance(a, float) and isinstance(b, float):
        return [] if math.isclose(a, b, rel_tol=tol, abs_tol=0.0) else [f"{caminho}: {a!r} != {b!r}"]
    return [] if a == b else [f"{caminho}: {a!r} != {b!r}"]


def main() -> int:
    run_experiment.consolidar()
    novo = json.loads((TMP / "metricas.json").read_text(encoding="utf-8"))
    versionado = json.loads((RAIZ / "results" / "metricas.json").read_text(encoding="utf-8"))
    # A razao de estabilidade entrou depois da v1.0; o metricas.json versionado nao a grava.
    for arq in novo.get("estabilidade", {}).values():
        arq["acuracia_exata"].pop("razao", None)
    difs = comparar(novo, versionado)
    div_igual = ((TMP / "divergencias.jsonl").read_text(encoding="utf-8")
                 == (RAIZ / "results" / "divergencias.jsonl").read_text(encoding="utf-8"))
    shutil.rmtree(TMP, ignore_errors=True)
    if difs or not div_igual:
        print("As metricas recalculadas NAO batem com as versionadas:")
        for d in difs[:20]:
            print("  ", d)
        if not div_igual:
            print("   divergencias.jsonl diferente")
        return 1
    print("OK: metricas, testes estatisticos e divergencias recalculados batem com results/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
