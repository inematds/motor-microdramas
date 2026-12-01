---
name: criar-historia
description: Arquiteto narrativo — transforma a memória (premissa, elenco, segredos) num arco de N cenas com conflitos que escalam (StoryEngine · 03). Grava arco.json e conflitos.json. Gatilho: "motor.py historia".
---

# Criar história (StoryEngine · 03 — arquiteto narrativo)

## O ciclo (repetir 2–3 vezes no piloto, subindo o risco a cada volta)
Vilão cria armadilha → protagonista conhece o perigo → quem tem a vantagem prepara a reação →
vilão é surpreendido e derrotado → recompensa + nova ameaça.

## As 5 regras da retenção
1. **PERGUNTA PRIMEIRO** — a cena 1 abre num momento extraordinário que faz perguntar "por quê?".
2. **FAÇA A GENTE SE IMPORTAR** — cedo, a protagonista faz algo justo e é maltratada por isso.
3. **O PÚBLICO SABE MAIS** — o público vê o perigo/segredo antes dos personagens.
4. **TODA BATIDA VIRA** — `valencia` alterna (+ bom para a protagonista, − ruim); ligue com "mas"/"então".
5. **PAGUE, DEPOIS REABRA** — a última cena entrega a vitória e abre uma ameaça maior.

## Também
- Humor em ≥ 1/3 das cenas (contraste entre pensamento e fala é o melhor).
- Romance avança em ≥ 3 cenas, devagar.
- Escalada: cada conflito é maior que o anterior.
- Episódios: marque `fim_de_episodio: true` nas cenas que terminam num gancho forte, a cada
  ~60–90 s de filme (≈ 3–4 cenas). A última cena também.
- Marque `chave: true` em até 6 cenas de maior emoção (viram animação de verdade).

## Saída (JSON)
```
{"arco": [{"cena": 1, "batida", "ciclo": 1, "valencia": "+"|"-", "local" (id do cenário),
           "personagens": [ids], "objetivo", "virada", "humor": bool, "romance": bool,
           "fim_de_episodio": bool, "chave": bool, "duracao_s": ~20}],
 "conflitos": [{"id", "descricao", "aberto_na_cena", "resolvido_na_cena" (ou null), "escala": 1-5}]}
```
