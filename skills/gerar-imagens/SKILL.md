---
name: gerar-imagens
description: Produção (06a) — fichas visuais dos personagens, pranchas dos cenários e uma imagem 9:16 por plano no Agnes (grátis), com os retratos como referência para o rosto não mudar. Gatilho: "motor.py fichas", "motor.py produzir".
---

# Gerar imagens (Produção · 06a)

Código: `motor/producao.py` (`fichas`, `imagens_cena`) + `motor/provedores.py` (`agnes_imagem`).

1. `python3 motor.py fichas <hid>` → `fichas/<personagem>.png` (retrato de referência) e `cenarios/<id>.png`.
   **Confira a folha dos retratos antes do lote**: rosto errado aqui = rosto errado no filme todo.
2. `python3 motor.py produzir <hid> --video camera` → `imagens/cNNpMM.png`, um por plano.
   Referências (máx. 2, regra medida do Agnes): os retratos de quem está no quadro; se só uma pessoa, o cenário.

Armadilhas medidas (`agnes-nei/NOTAS-API.md`): prompt em INGLÊS (português cai no filtro), `size` em pixels
(`ratio` é ignorado no img2img), 503 frequente (o código tenta de novo), URL temporária (baixa na hora).
Refazer uma imagem: apague o PNG e rode `produzir --so N` de novo (o resto é pulado).
