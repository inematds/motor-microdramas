---
name: verificar
description: Controle (08) — confere continuidade, segredos (ninguém age sobre o que não sabe), regras do universo (mudo não fala) e retenção (gancho, virada, humor) por regra, sem opinião de LLM. Gatilho: "motor.py verificar".
---

# Verificar (08)

Código: `motor/verificar.py`. `python3 motor.py verificar <hid>` sai 1 se houver ERRO; avisos não barram.

ERRO: local ou personagem inexistente; fala de quem não está na cena; personagem `mudo` falando em voz alta;
personagem usando um segredo antes de saber (lê `segredos.json` + `revela` das cenas anteriores); cena sem gancho.
AVISO: segredo descoberto e usado na mesma cena; valência repetida ("toda batida vira"); fala com mais de 18
palavras; nenhuma cena com humor.

Corrigir: `python3 motor.py cenas <hid> --so N --refazer` e verificar de novo. Antes de produzir, sempre 0 erros.
