"""Gera as paginas de consulta em docs/ a partir dos dados e do codigo do repositorio.

Uso (ambiente principal, com os arquivos de terceiros no lugar):
    python scripts/gerar_docs.py

Gera:
    docs/comandos_e_parafrases.md  os 100 comandos canonicos, as parafrases e o gabarito
    docs/base_conhecimento.md      os 84 documentos da base da arquitetura LLM+RAG
    docs/prompt_llm_rag.md         a mensagem de sistema, as opcoes do Ollama e um exemplo de mensagem de usuario

Nada aqui e escrito a mao: as paginas sao refeitas a partir de data/ e de src/tcc/.
"""

from __future__ import annotations

import json
from pathlib import Path

from tcc import config
from tcc.arch_llm_rag import ArquiteturaLLMRAG
from tcc.domain import carregar_dominio
from tcc.io_utils import ler_jsonl

DOCS = config.RAIZ / "docs"
AVISO = "<!-- Gerado por scripts/gerar_docs.py. Nao edite a mao. -->\n"


def _cel(texto: str) -> str:
    return str(texto).replace("|", "\\|")


def comandos_e_parafrases() -> str:
    originais = {r["id"]: r for r in ler_jsonl(config.ARQ_COMANDOS_ORIGINAL)}
    parafrases = {r["origem_id"]: r for r in ler_jsonl(config.ARQ_COMANDOS_PARAFRASE)}
    L = [AVISO, "# Comandos canônicos e paráfrases", "",
         "Os 100 comandos de C_original, a paráfrase de cada um em C_paráfrase, o nível de distância "
         "da paráfrase (Seção 3.2.4 do TCC) e o gabarito, que é o mesmo para o comando e a sua paráfrase.",
         "", "Fontes: `data/comandos_original.jsonl` e `data/comandos_parafrase.jsonl`.", "",
         "| Nº | Nível | Ação | Comando canônico | Paráfrase | Gabarito |",
         "|---:|---:|---|---|---|---|"]
    for i, (oid, o) in enumerate(sorted(originais.items()), start=1):
        p = parafrases[oid]
        gab = json.dumps(o["gabarito"], ensure_ascii=False)
        L.append(f"| {i} | {p['nivel']} | `{o['gabarito']['acao']}` | {_cel(o['texto'])} | "
                 f"{_cel(p['texto'])} | `{_cel(gab)}` |")
    return "\n".join(L) + "\n"


def base_conhecimento(kb: list[dict]) -> str:
    L = [AVISO, "# Base de conhecimento da arquitetura LLM+RAG", "",
         f"Os {len(kb)} documentos da base (Seção 3.3.2 do TCC). A coluna Texto é o conteúdo inserido "
         "no *prompt* quando o documento é recuperado; a coluna Termos é usada na recuperação por TF-IDF.",
         "", "Fonte: `data/base_conhecimento.json`, gerado por `construir_kb` em `src/tcc/arch_llm_rag.py`.", "",
         "| Tipo | Nome | Texto | Termos de indexação |", "|---|---|---|---|"]
    for d in kb:
        L.append(f"| {d['tipo']} | {_cel(d['nome'])} | {_cel(d['texto'])} | {_cel(', '.join(d['termos']))} |")
    return "\n".join(L) + "\n"


def prompt_llm_rag(arq: ArquiteturaLLMRAG) -> str:
    exemplo = (config.DIR_DADOS / "exemplo_mensagem_usuario.txt").read_text(encoding="utf-8").strip()
    opcoes = {"format": "json", "think": False, "temperature": 0.0, "seed": config.SEED,
              "num_ctx": config.NUM_CTX, "num_predict": 1024, "top_p": 1.0}
    return "\n".join([
        AVISO, "# Prompt da arquitetura LLM+RAG", "",
        "Mensagem de sistema, igual em todas as chamadas (Seção 3.3.2 do TCC). Montada por "
        "`_montar_system` em `src/tcc/arch_llm_rag.py`.", "",
        "```text", arq._system, "```", "",
        "## Opções enviadas ao Ollama", "",
        "```json", json.dumps(opcoes, indent=2), "```", "",
        "## Exemplo de mensagem de usuário", "",
        "Para o comando `take a peach from the shelf` (`data/exemplo_mensagem_usuario.txt`):", "",
        "```text", exemplo, "```", "",
    ])


def main() -> int:
    DOCS.mkdir(exist_ok=True)
    dominio = carregar_dominio(str(config.DIR_DOMINIO))
    arq = ArquiteturaLLMRAG(dominio)  # nao chama o Ollama: so monta a base e o prompt
    paginas = {
        "comandos_e_parafrases.md": comandos_e_parafrases(),
        "base_conhecimento.md": base_conhecimento(arq.kb),
        "prompt_llm_rag.md": prompt_llm_rag(arq),
    }
    for nome, texto in paginas.items():
        (DOCS / nome).write_text(texto, encoding="utf-8")
        print(f"docs/{nome}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
