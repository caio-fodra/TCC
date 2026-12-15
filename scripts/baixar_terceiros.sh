#!/usr/bin/env bash
# Baixa os arquivos de terceiros que o codigo usa e que nao sao redistribuidos aqui (ver README),
# nos commits usados no experimento. Rode na raiz do repositorio (Git Bash, Linux ou macOS).
set -euo pipefail
GEN=eea62042201b8fac0127add831f2e2370c02b3c1   # RoboCupAtHome/CommandGenerator, 16/04/2026
CT=af2972f0670afbb068701f1dc5281c0efac5045c    # RoboCupAtHome/CompetitionTemplate, 01/04/2026
for f in gpsr_commands.py knowledge.py __init__.py; do
  curl -fsSL --create-dirs -o "vendor/robocupathome_generator/$f" \
    "https://raw.githubusercontent.com/RoboCupAtHome/CommandGenerator/$GEN/src/robocupathome_generator/$f"
done
for f in maps/location_names.md maps/room_names.md names/names.md objects/objects.md; do
  curl -fsSL --create-dirs -o "data/domain/$f" \
    "https://raw.githubusercontent.com/RoboCupAtHome/CompetitionTemplate/$CT/$f"
done
echo "Arquivos de terceiros em vendor/robocupathome_generator/ e data/domain/."
