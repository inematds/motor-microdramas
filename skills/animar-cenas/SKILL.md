---
name: animar-cenas
description: Produção (06c) — anima o plano de reação das cenas-chave no Agnes vídeo (grátis) e/ou no Kling pela assinatura (gasta crédito, só com OK). O resto do filme é movimento de câmera em código. Gatilho: "animar", "versão kling", "comparar agnes e kling".
---

# Animar cenas (Produção · 06c)

Código: `motor/producao.py` (`animar_cena`, `plano_kling`) + `motor/provedores.py` + `motor/camera.py`.

- Todo plano vira um clipe com **movimento de câmera em código** (ffmpeg: push-in, pull-out, pan, tilt,
  respiro, tremor). É grátis e não muda o rosto. Não é animação: é o "manhua animado".
- O diretor marca `animar: true` no plano de **reação** de até 6 cenas-chave (sem boca falando, porque a voz
  é dublada). Esse plano vira vídeo de verdade:
  - `--video agnes` → agnes-video-2.5-flash (grátis, 5 req/min);
  - `--video kling` → CLI oficial `kling` pela assinatura (kling-video-v3_0, 720p, sem som);
  - `--video ambos` → os dois, para comparar (`renderizar --variantes camera,agnes,kling`).
- **Kling gasta crédito.** Sempre primeiro `python3 motor.py produzir <hid> --video kling --seco` (clipes,
  créditos: 6/s em 720p sem som, medido; saldo) e só depois `--aprovado="<palavras do OK>"`. Teto: `config.yaml › kling.max_creditos`.
  A resposta crua de cada pedido fica em `clipes/<plano>.kling.mp4.kling.json` e o gasto em `gastos.json`.
