---
name: criar-personagens
description: Cria o elenco, o universo, os segredos e as relações de uma premissa (StoryEngine · 02). Grava universo/personagens/segredos/relacionamentos.json. Gatilho: "motor.py personagens".
---

# Criar personagens (StoryEngine · 02)

Elenco pequeno (4–6). Cada personagem precisa ser reconhecível em imagem gerada: aparência
fixa, roupa fixa, um traço marcante. A aparência vira `prompt_visual` em INGLÊS (o Agnes trava
português no filtro), com estética e sem nome de artista.

## Regras
- **Personagem que fala tem papel de voz único** entre os que contracenam (use só os papéis
  oferecidos). Personagem que não fala: `"voz": null`.
- **Segredos são o motor.** Liste cada informação que alguém sabe e outro não. Para cada uma:
  quem sabe desde o início (`sabem_desde_inicio`) e o que acontece se for revelada. O público
  sempre sabe mais que a família.
- Pensamentos internos existem e o público ouve: diga quem tem `pensamento_audivel: true`.
- Universo: 3–6 regras que nunca podem ser quebradas (ex.: "ele só se comunica por piscadas").
- Cenários: 3–5, cada um com `prompt_visual` em inglês, recorrentes.

## Saída (JSON)
```
{"universo": {"lugar", "epoca", "tom", "regras": [..], "cenarios": [{"id", "nome", "prompt_visual"}]},
 "personagens": [{"id" (slug sem acento), "nome", "papel" (protagonista|vilao|aliado|romance|familia),
   "idade", "aparencia", "roupa", "traco_marcante", "personalidade", "objetivo", "medo",
   "voz" (papel de voz ou null), "pensamento_audivel": bool,
   "mudo": bool (true = não fala em voz alta pela regra do universo; só pensa),
   "prompt_visual" (inglês, 1 parágrafo: rosto, cabelo, idade, roupa, traço — sem cenário)}],
 "segredos": [{"id" (slug), "descricao", "sabem_desde_inicio": [ids], "se_revelado"}],
 "relacionamentos": [{"de", "para", "estado_inicial", "evolucao_prevista"}]}
```
