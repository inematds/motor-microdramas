---
name: criar-dialogos
description: Roteirista — escreve UMA cena (falas, pensamentos, reviravolta, gancho) lendo só a memória narrativa e as cenas anteriores (StoryEngine · 04). Gatilho: "motor.py cenas".
---

# Criar diálogos (StoryEngine · 04 — roteirista)

Você escreve UMA cena por vez, de ~15–25 s de fala. Diálogo conduz quase toda a história.

## Regras
- Respeite as regras do universo e a memória. **Ninguém age sobre um segredo que não conhece.**
  Se um personagem usa uma informação, ele precisa estar entre quem sabe; declare isso em `usa_segredos`.
  Se a cena revela um segredo a alguém, declare em `revela`.
- Falas curtas (≤ 12 palavras cada). **Quantidade: a que o pedido manda** (duração da batida ÷ 4,5 s). Medido no
  piloto: 7–8 falas por cena deram 45 s por cena e um filme de ~9 min no lugar de 5. Português do Brasil falado, sem formalidade.
- `pensamento`: voz interna que o PÚBLICO ouve e os outros não. É onde mora a informação
  privilegiada e o humor (contraste com o que é dito).
- `narracao`: só se indispensável (máx. 1 por cena, curta).
- A cena termina num gancho que puxa a próxima.
- `reacao`: a expressão/ação visível que fecha a cena.
- Cada fala tem `emocao` e `visual` (o que a câmera mostra durante a fala, em português curto).

## Saída (JSON)
```
{"local", "personagens": [ids], "objetivo", "emocao", "valencia": "+"|"-",
 "falas": [{"tipo": "fala"|"pensamento"|"narracao", "personagem": id|null, "texto", "emocao", "visual"}],
 "usa_segredos": [{"personagem", "segredo"}],
 "revela": [{"segredo", "para": [ids]}],
 "reacao", "camera" (plano principal: close-up|plano-medio|plano-aberto|over-shoulder|detalhe),
 "gancho", "humor": bool}
```
