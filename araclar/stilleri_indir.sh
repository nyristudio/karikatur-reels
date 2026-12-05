#!/bin/bash
# Stil kütüphanesi depolarını /home/claude/repos altına indirir (bkz. stiller/STILLER.md)
mkdir -p /home/claude/repos && cd /home/claude/repos
for r in JohnHeibel/ClaudeAnimationBase lemomo-ai/lemo-opuscar feitangyuan/onetake pyang5166/gbro-collage-broll \
         heygen-com/hyperframes OpenMontageInc/OpenMontage; do
  d=$(basename $r); [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git"
done
ls
