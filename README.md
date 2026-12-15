# Rasa e LLM+RAG na interpretação de comandos da RoboCup@Home

[![testes](https://github.com/caio-fodra/TCC/actions/workflows/testes.yml/badge.svg)](https://github.com/caio-fodra/TCC/actions/workflows/testes.yml)

Comparação pareada de duas arquiteturas que convertem um comando da prova GPSR da RoboCup@Home em um registro estruturado (ação e campos): **Rasa** (intenções e entidades) e **LLM+RAG** (Qwen3:4B-Instruct local, via Ollama, com uma base de conhecimento do domínio). As duas foram avaliadas nos mesmos 100 comandos canônicos e nas 100 paráfrases desses comandos.

*In English:* paired comparison of a Rasa intent/entity pipeline and a local LLM+RAG pipeline (Qwen3-4B-Instruct via Ollama) for parsing RoboCup@Home GPSR commands into structured records, on 100 canonical commands and 100 LLM-written paraphrases. Rasa gets all canonical commands right but only 39% of the paraphrases; LLM+RAG stays at 81–85% on both, at about 10 s per command on CPU.

## Resultados

| Arquitetura | Acurácia (canônicos) | Acurácia (paráfrases) | Estabilidade (Δ = canônico − paráfrase) | Latência mediana (canônicos / paráfrases) |
|---|---:|---:|---:|---:|
| Rasa | 100% | 39% | +61,0 p.p. | 0,012 s / 0,012 s |
| LLM+RAG | 81% | 85% | −4,0 p.p. | 10,69 s / 9,60 s |

Acurácia por correspondência exata (todos os campos certos). Latência em CPU (Intel Core i5-10210U, 12 GB, sem GPU). Tabelas completas, intervalos de confiança e testes estatísticos em [`results/relatorio_metricas.md`](results/relatorio_metricas.md).

## Conferir os resultados em um minuto

Sem Rasa, sem Ollama e sem GPU: o script abaixo refaz todas as métricas, os testes estatísticos e a lista de divergências a partir das saídas gravadas em `results/execucoes/` (o registro produzido e a latência de cada comando) e compara com os arquivos de `results/`.

```bash
bash scripts/baixar_terceiros.sh        # gerador oficial e arquivos do domínio, nos commits usados
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt && pip install -e .
python -m pytest -q                     # testes
python scripts/reproduzir_metricas.py   # "OK: ... batem com results/"
```

O mesmo roteiro roda a cada *push* no GitHub Actions (selo acima).

## Para consultar sem rodar nada

| O quê | Onde |
|---|---|
| Os 100 comandos, as 100 paráfrases (com o nível) e o gabarito | [`docs/comandos_e_parafrases.md`](docs/comandos_e_parafrases.md) |
| Os 84 documentos da base de conhecimento | [`docs/base_conhecimento.md`](docs/base_conhecimento.md) |
| O *prompt* e as opções da arquitetura LLM+RAG | [`docs/prompt_llm_rag.md`](docs/prompt_llm_rag.md) |
| Todas as métricas | [`results/relatorio_metricas.md`](results/relatorio_metricas.md) |
| Cada erro, com a saída e o gabarito | [`results/divergencias.jsonl`](results/divergencias.jsonl) |

As três páginas de `docs/` são geradas por `scripts/gerar_docs.py` a partir de `data/` e de `src/tcc/`.

## Sobre o trabalho

Código, dados e resultados do Trabalho de Conclusão de Curso:

- **Título:** "Avaliação comparativa entre uma arquitetura baseada em intenção e entidade com Rasa e uma arquitetura LLM+RAG para interpretação de comandos textuais em robôs de serviço".
- **Autor:** Caio Augusto Prato Fodra.
- **Orientador:** Prof. Dr. João Alberto Fabro.
- **Curso:** Bacharelado em Sistemas de Informação, Universidade Tecnológica Federal do Paraná (UTFPR), Câmpus Curitiba, 2026.

## Desenho do experimento

**Conjuntos de teste:**
- 100 comandos canônicos de uma única ação, gerados pela gramática do gerador oficial de comandos da prova GPSR;
- 100 paráfrases desses comandos, uma por comando, em cinco níveis de distância. As paráfrases foram geradas pelo modelo Claude Opus 5.5 num *workflow* descrito na Seção 3.2.4 do TCC.

**Avaliação:**
- acurácia por correspondência exata, com intervalo de Wilson;
- precisão, revocação e F1 por campo;
- latência;
- testes de McNemar e de Wilcoxon, com correção de Holm.

## Onde está cada parte do TCC

| No TCC | Neste repositório |
|---|---|
| Apêndice A (domínio experimental) e Seção 3.2.1 | arquivos do CompetitionTemplate (não incluídos, ver "Arquivos de terceiros"); leitura em `src/tcc/domain.py` |
| Apêndice B (comandos e paráfrases) e Seções 3.2.2 e 3.2.3 | `data/comandos_original.jsonl` e `data/comandos_parafrase.jsonl`; geração em `src/tcc/annotated_generator.py` e `src/tcc/generate_dataset.py` |
| Apêndice C (base de conhecimento) | `data/base_conhecimento.json`, gerado por `construir_kb` em `src/tcc/arch_llm_rag.py` |
| Apêndice D (instruções de geração e de verificação das paráfrases) e Seção 3.2.4 | `REGRAS` em `src/tcc/paraphrase.py`, `LENTES` em `scripts/gerar_parafrases.workflow.js`, `src/tcc/surface.py` e o registro das execuções em `data/parafrases_claude_registro.json` |
| Apêndice E (*prompt* da arquitetura LLM+RAG) e Seção 3.3.2 | `src/tcc/arch_llm_rag.py`; mensagem de usuário do exemplo em `data/exemplo_mensagem_usuario.txt` |
| Seção 3.3.1 (arquitetura Rasa) e quadro do *pipeline* | `rasa_project/config.yml`, `rasa_project/domain.yml`, `rasa_project/data/nlu.yml`; geração em `src/tcc/build_rasa_data.py`; cliente em `src/tcc/arch_rasa.py` |
| Seções 3.4 e 3.5 (métricas e procedimento) | `src/tcc/evaluate.py`, `src/tcc/stats.py`, `src/tcc/run_experiment.py` |
| Capítulo 4 (resultados) | `results/metricas.json`, `results/relatorio_metricas.md`, `results/divergencias.jsonl` e as saídas brutas, com a latência de cada comando, em `results/execucoes/` |
| Quadro do ambiente (Seção 4.1) | `results/ambiente_rasa.json` e `results/ambiente_llm_rag.json` |

## Versões usadas

As versões são as do quadro do ambiente de execução do TCC:

| Componente | Versão |
|---|---|
| Processador | Intel Core i5-10210U (1,6 GHz) |
| Memória | 12 GB |
| GPU | não utilizada (inferência em CPU) |
| Sistema operacional | Windows 11 |
| Python (experimento) | 3.12.4 |
| Python (servidor Rasa) | 3.10.11 |
| Rasa | 3.6.21 |
| Ollama | 0.40.14 |
| Modelo avaliado (LLM+RAG) | Qwen3-4B-Instruct-2507 (`qwen3:4b-instruct`, digest `0edcdef34593`) |
| Modelo parafraseador | Claude Opus 5.5, executado na nuvem |

## Arquivos de terceiros (não incluídos)

O gerador oficial de comandos ([RoboCupAtHome/CommandGenerator](https://github.com/RoboCupAtHome/CommandGenerator)) e os arquivos do domínio ([RoboCupAtHome/CompetitionTemplate](https://github.com/RoboCupAtHome/CompetitionTemplate)) não têm licença publicada, por isso não são redistribuídos aqui. O código espera encontrá-los nestes caminhos:

| Arquivo | Origem (commit) | Caminho neste repositório |
|---|---|---|
| `gpsr_commands.py`, `knowledge.py`, `__init__.py` | CommandGenerator, `eea62042201b8fac0127add831f2e2370c02b3c1` (16/04/2026), pasta `src/robocupathome_generator/` | `vendor/robocupathome_generator/` |
| `maps/location_names.md`, `maps/room_names.md`, `names/names.md`, `objects/objects.md` | CompetitionTemplate, `af2972f0670afbb068701f1dc5281c0efac5045c` (01/04/2026) | `data/domain/` |

Para baixá-los, rode na raiz do repositório (Git Bash, Linux ou macOS):

```bash
bash scripts/baixar_terceiros.sh
```

Os dois caminhos estão no `.gitignore`.

Os arquivos do domínio usados no experimento são idênticos, byte a byte, aos desse commit.

O código do gerador usado no experimento é o desse commit, com uma diferença: em `knowledge.py`, a função `_read_data` abre o arquivo com `open(file_path, "r", encoding="utf-8")`. Os quatro arquivos do domínio só têm caracteres ASCII, então o conteúdo lido é o mesmo com ou sem essa opção.

Além disso, a cópia usada difere do commit em pontos que não mudam o comportamento: formatação, comentários e docstrings, a falta de um `import` não usado (`cached_property`) e a falta do bloco `if __name__ == "__main__"` de `knowledge.py`. As listas, os *templates* e o sorteio de comandos são os mesmos.

## Como reproduzir

O roteiro completo, em PowerShell, está em `scripts/run_all.ps1`. São dois ambientes Python, porque o Rasa 3.6 exige Python 3.10.

**Preparação**, uma vez:

```bash
# Ambiente principal (Python 3.12)
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

# Ambiente do Rasa (Python 3.10), usado só para treinar e servir o modelo
py -3.10 -m venv .venv-rasa
.venv-rasa\Scripts\Activate.ps1
pip install -r requirements-rasa.txt

# Modelo do Ollama
ollama pull qwen3:4b-instruct
```

**1. Comandos canônicos** (ambiente 3.12). Os comandos gerados já estão em `data/comandos_original.jsonl`:

```bash
python -m tcc.generate_dataset -n 100 --seed 42
python -m tcc.generate_dataset --self-check -n 5000   # confere a consistência do gabarito
```

**2. Paráfrases.**
- Elas foram geradas pelo *workflow* `scripts/gerar_parafrases.workflow.js`, executado no Claude Code com agentes do modelo Claude Opus 5.5 (`PARAFRASEADOR` em `src/tcc/paraphrase.py`).
- A entrada do *workflow* é a saída de `python -m tcc.paraphrase --itens`.
- A saída está em `data/parafrases_claude.jsonl`, e o registro das duas execuções, em `data/parafrases_claude_registro.json`.
- A docstring da função `problemas_de_verbo` (`src/tcc/paraphrase.py`) diz que "a revisao manual continua sendo a garantia final do sentido", mas essa revisão não foi feita (Seção 3.2.4 do TCC).
- O passo seguinte confere as regras verificáveis e grava `data/comandos_parafrase.jsonl`:

```bash
python -m tcc.paraphrase --finalizar
```

**3. Dados de treino do Rasa** (ambiente 3.12). Este passo grava `rasa_project/data/nlu.yml`, `domain.yml` e `config.yml`:

```bash
python -m tcc.build_rasa_data --n 3000
```

O `config.yml` deste repositório é o arquivo como ficou depois do `rasa train`, que o reescreve com outro recuo e acrescenta a linha `assistant_id`. O conteúdo é o mesmo que este passo gera.

**4. Treino e servidor do Rasa** (ambiente 3.10). Deixe o servidor rodando:

```bash
cd rasa_project
rasa train
rasa run --enable-api --port 5005
```

**5. Execução** (ambiente 3.12), uma arquitetura por vez, para que as duas não disputem memória durante a medição de latência:

```bash
# Passada do Rasa: servidor do Rasa no ar e Ollama parado
python -m tcc.run_experiment --arquiteturas rasa
# Passada do LLM+RAG: Ollama no ar (ollama serve) e Rasa parado
python -m tcc.run_experiment --arquiteturas llm_rag
```

**6. Avaliação:**

```bash
python -m tcc.run_experiment --consolidar   # results/metricas.json e results/divergencias.jsonl
python -m tcc.report                        # results/relatorio_metricas.md
```

A estabilidade é a diferença Δ = Acurácia(canônico) − Acurácia(paráfrase), em pontos percentuais (Equação 5 do TCC): valor positivo indica queda nas paráfrases; negativo, ganho. As novas execuções gravam também, em `results/metricas.json`, a razão paráfrase/canônico, só como indicador auxiliar (o arquivo versionado, da v1.0, tem só a diferença).

**7. Testes** (ambiente 3.12, com os arquivos de terceiros no lugar):

```bash
python -m pytest
```

## Registro da geração das paráfrases

`data/parafrases_claude_registro.json` guarda as duas execuções do *workflow*: o *script* usado, as respostas de cada agente e o histórico de aprovações e reprovações.

A única mudança em relação ao arquivo original está nos dois valores de `scriptPath`. Eles traziam o caminho local do *script* na máquina do autor e foram trocados por `<caminho local omitido>`.

## Como citar

Os dados de citação estão em [`CITATION.cff`](CITATION.cff); o GitHub mostra a referência pronta no botão "Cite this repository".

## Licença

Os arquivos deste repositório estão sob a licença MIT (`LICENSE`). Ela não cobre os arquivos de terceiros descritos acima, que não fazem parte do repositório.
