#!/bin/bash
# uso: generar.sh <clave> <semilla> [ancho alto pasos]  (necesita SD=carpeta con src/sdcpp y models)
set -e
D=$(cd "$(dirname "$0")" && pwd); K=$1; SEED=$2; W=${3:-832}; H=${4:-1024}; N=${5:-8}
P=$(cd "$D" && python3 -c "import sys,animales as a;print(a.ESTILO+a.ANIMALES[sys.argv[1]]['desc'])" "$K")
mkdir -p "$SD/raw"
"$SD/src/sdcpp/build/bin/sd-cli" --diffusion-model "$SD/models/zit.gguf" --vae "$SD/models/vae.safetensors" \
 --llm "$SD/models/qwen.gguf" --lora-model-dir "$SD/models" -p "$P<lora:coloring:${LORA:-0.8}>" \
 --cfg-scale 1.0 --steps $N -W $W -H $H --seed $SEED --diffusion-fa -t 4 -o "$SD/raw/${K}_$SEED.png"
