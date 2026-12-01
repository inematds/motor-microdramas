# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-11-30 | verificar acusou 3 "segredo usado sem saber" que eram revelação + uso na mesma cena | revelação declarada na própria cena conta para a cena; vira aviso, não erro | prompt |
| 2026-11-30 | LLM deu o mesmo papel de voz ao vilão e ao par romântico | `story.personagens` redistribui papel repetido | prompt |
| 2026-11-30 | trilha não baixou: `musica_v1.py` não lê o `.env` e o Pixabay não tem chave | `pipeline.trilha` exporta o `.env` do inemavox e usa `--prefer freesound` | infra |
| 2026-11-30 | edge-tts 7.2.7 do venv do inemavox: 403 da Microsoft | `uvx --from 'edge-tts>=7.4'`, isolado, sem mexer no inemavox | infra |
