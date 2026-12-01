# Canal — piloto (só acrescentar; nunca reescrever)

Conhecimento do projeto que a compactação perde: fatos descobertos, aprendizados, glossário, armadilhas, onde estão as coisas.
Não é estado da tarefa (isso vai em state/plan/progress). Preencha cedo — o hook avisa na faixa 1 (~50% do contexto).

Formato: `- AAAA-MM-DD HH:MM · fato|aprendizado|glossário|armadilha · texto`

- 22:20 premissas geradas por `motor.py premissas` (claude -p opus): o-patriarca-pisca, a-ferreira-que-ouve-o-metal, a-telefonista-de-petropolis. Aguardando escolha do Nei + OK do Kling (~270 créditos para 6 clipes-chave de 5 s; saldo 2504.8).
- Armadilhas: videoanima vid_klingai usa fal.ai (PROIBIDO) → usar kling CLI como microdrama-diario/kling.py. chatterbox já gravou silêncio dizendo ok → volumedetect em todo wav. Vozes disponíveis: rachel, bella, nei..nei5 (masculinas = voz do Nei).
- 23:35 ESTADO: piloto "patriarca" produzido e renderizado (3 variantes camera/agnes/kling) em ~/projetos/output/motor-microdramas/patriarca/ (filme-<var>.mp4, episodios/<var>/epNN.mp4, cenas/, clipes/, imagens/, vozes/, gastos.json). Filme câmera 487 s, 4 episódios (106–150 s). Kling gastou 180 créditos MEDIDOS (2504.8→2324.8; 6/s sem som 720p). Agnes vídeo grátis.
- Ordens do Nei: premissa 1 (o-patriarca-pisca); "kling sim"; vozes novas pelo Edge; versão Agnes também p/ comparar; publicar no portal; vídeo sobre a ferramenta no lives3 em 9x16 e 16x9 no guia; PDF de referência no guia para download (copiado em guia/assets/motor_microdrama.pdf, link nos 3 idiomas + README "Baseado em").
- Guia: fonte em guia/src/ (corpo.pt/en/es.html + estilo.css + scripts.html; `python3 guia/src/montar.py` gera index). Marcadores a preencher: __FATO_MEDIDO__ __PLANOS__ __ELENCO_H__ (1037) __COMPARAR_H__ (948) __AGNES_TXT__ __KLING_TXT__ __VIDEO_SUB__ __VIDEOS__ __NUMEROS__ __PROVA_SUB__. Assets prontos: banner(-en/-es), banner-grade(-en/-es), hero.jpg, quem-*.jpg, elenco.jpg, comparar.jpg.
- Explicavideo: bot /explicavideo não tem disparo por terminal; usar scripts/explicavideo-fase.sh ficha|visual + ~/projetos/explicavideos/bot/avatar.sh e entrega.sh. Pasta: ~/projetos/explicavideos/textos/motor-microdramas (FATOS.md pronto, falta __MATERIAL__).
- Armadilhas: Agnes vídeo recusa aspect_ratio no keyframe (corrigido); estado.json race (corrigido com RLock+tmp único); edge-tts 403 no venv inemavox (uvx); musica_v1 precisa exportar .env do inemavox e --prefer freesound; pkill -f é barrado por gancho (matar por PID).
- Pendente: vídeos do guia, ficha→avatar→visual→entrega do explicavideo, preencher guia, revisor independente, push inematds/motor-microdramas + Pages, atualiza-portal, commit.
