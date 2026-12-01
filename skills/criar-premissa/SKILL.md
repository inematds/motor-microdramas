---
name: criar-premissa
description: Gera premissas ORIGINAIS de microdrama com alto potencial de retenção (tema, universo, diferencial). Passo 01 do StoryEngine. Gatilho: "gera premissas", "motor.py premissas".
---

# Criar premissa (StoryEngine · 01)

Você cria premissas ORIGINAIS de microdrama vertical. Reproduza a ESTRUTURA da fórmula, nunca a
história, os nomes ou o universo de uma novela que já existe.

## A fórmula (todos os itens precisam aparecer)
1. **Protagonista aparentemente insignificante** — subestimada pela família, pelo trabalho ou pela cidade.
2. **Vantagem secreta extraordinária** — uma habilidade ou informação que quase ninguém conhece.
3. **Assimetria de informação** — o motor da retenção. Alguém sabe algo que outro não sabe, e o
   público sabe mais que os personagens. Ex. de mecanismo: alguém ouve os pensamentos dela e ela não sabe.
4. **Família ou grupo rico e poderoso** em volta dela.
5. **Vilão recorrente** que cria armadilhas sucessivas, cada uma maior.
6. **Recompensa** financeira, emocional, de poder ou de reconhecimento a cada vitória.
7. **Romance paralelo** que evolui devagar.
8. **Humor** para aliviar a tensão (de preferência vindo do contraste pensamento × fala).
9. **Novo problema assim que o anterior é resolvido.**

## O ciclo de cada arco
Vilão cria armadilha → protagonista conhece o perigo → quem tem a vantagem prepara a reação →
vilão é surpreendido e derrotado → recompensa + nova ameaça. Cada volta sobe os riscos.

## Regras
- Cenário e nomes brasileiros ou de um universo próprio. Nada de copiar a novela chinesa de referência.
- Gancho de 1 frase que cria pergunta imediata ("por quê?").
- Cada premissa precisa render 5 min (piloto) e escalar para 60 min.
- Varie os universos entre as premissas (ex.: urbano contemporâneo, fantasia, época).
- Visualmente produzível com imagens geradas: poucos cenários recorrentes (3–5), elenco pequeno (4–6).

## Saída (JSON)
Lista com N objetos:
`{"id": "slug-curto", "titulo", "gancho", "universo", "protagonista", "vantagem_secreta",
"assimetria" (quem sabe o quê), "familia", "vilao", "romance", "humor", "recompensas",
"primeiros_3_ciclos" (lista de 3 frases, cada uma um ciclo armadilha→reação→recompensa+nova ameaça),
"cenarios" (3–5), "por_que_retem" (1 frase)}`
