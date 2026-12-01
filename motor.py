#!/usr/bin/env python3
"""motor-microdramas — orquestrador. Um comando por passo; cada passo grava no disco e pode ser
refeito sozinho. A produção e o render não dependem da sessão da LLM.

  python3 motor.py premissas [--n 3] [--tema "..."]      01 StoryEngine: premissas originais
  python3 motor.py escolher <premissa-id> [--id <hid>]     abre a história
  python3 motor.py personagens <hid>                      02 elenco, universo, segredos, relações
  python3 motor.py historia <hid>                         03 arco e conflitos
  python3 motor.py cenas <hid> [--so 3,4] [--refazer]     04 diálogos, pensamentos, reviravoltas
  python3 motor.py verificar <hid>                        08 continuidade + segredos + retenção
  python3 motor.py dirigir <hid>                          05 planos, câmera, prompts visuais
  python3 motor.py produzir <hid> [--so 3] [--video camera|agnes|kling|ambos] [--aprovado "..."]
                                                          06 imagens, vozes, animação
  python3 motor.py renderizar <hid> [--variantes camera,agnes,kling]
                                                          07 filme 9:16 + episódios, uma versão por variante
  python3 motor.py vozes                                  cria as vozes novas (Edge → ref do chatterbox)
  python3 motor.py fichas <hid>                           retratos dos personagens e pranchas dos cenários
  python3 motor.py trilha <hid> [--busca "..."]           trilha de fundo pelo inemavox
  python3 motor.py refazer <hid> --cena N                 refaz uma cena (direção→produção→render)
  python3 motor.py tudo <hid>                             retoma de onde parou (estado.json)
  python3 motor.py status <hid>
"""
import argparse, json, sys

from motor import story
from motor.base import log


def lista(s):
    return [int(x) for x in s.split(',')] if s else None


def main(argv=None):
    ap = argparse.ArgumentParser(description='motor-microdramas')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('premissas'); p.add_argument('--n', type=int, default=3); p.add_argument('--tema')
    p = sub.add_parser('escolher'); p.add_argument('pid'); p.add_argument('--id')
    p = sub.add_parser('vozes')
    p = sub.add_parser('trilha'); p.add_argument('hid'); p.add_argument('--busca', default='suspense drama piano tension')
    p = sub.add_parser('fichas'); p.add_argument('hid')
    p = sub.add_parser('renderizar'); p.add_argument('hid'); p.add_argument('--variantes', default='camera')
    p.add_argument('--so')
    for nome in ('personagens', 'historia', 'verificar', 'dirigir', 'tudo', 'status'):
        p = sub.add_parser(nome); p.add_argument('hid')
    p = sub.add_parser('cenas'); p.add_argument('hid'); p.add_argument('--so'); p.add_argument('--refazer', action='store_true')
    p = sub.add_parser('produzir'); p.add_argument('hid'); p.add_argument('--so'); p.add_argument('--video')
    p.add_argument('--aprovado'); p.add_argument('--seco', action='store_true')
    p = sub.add_parser('refazer'); p.add_argument('hid'); p.add_argument('--cena', type=int, required=True)
    p.add_argument('--video'); p.add_argument('--aprovado')
    a = ap.parse_args(argv)

    if a.cmd == 'premissas':
        for x in story.premissas(a.n, a.tema):
            print(f'\n[{x["id"]}] {x["titulo"]}\n  gancho: {x["gancho"]}\n  vantagem: {x["vantagem_secreta"]}')
        return 0
    if a.cmd == 'escolher':
        m = story.escolher(a.pid, a.id); print(f'história aberta: {m.dir}'); return 0
    if a.cmd == 'personagens':
        story.personagens(a.hid); return 0
    if a.cmd == 'historia':
        story.arco(a.hid); return 0
    if a.cmd == 'cenas':
        story.cenas(a.hid, lista(a.so), a.refazer); return 0
    if a.cmd == 'verificar':
        from motor import verificar
        return verificar.rodar(a.hid)
    if a.cmd == 'dirigir':
        from motor import diretor
        diretor.dirigir(a.hid); return 0
    if a.cmd == 'produzir':
        from motor import producao
        return producao.produzir(a.hid, lista(a.so), a.video, a.aprovado, a.seco)
    if a.cmd == 'renderizar':
        from motor import render
        r = render.renderizar(a.hid, a.variantes.split(','), lista(a.so))
        print(json.dumps(r, ensure_ascii=False, indent=1)); return 0
    if a.cmd == 'vozes':
        from motor import vozes
        print(vozes.criar_refs()); return 0
    if a.cmd == 'fichas':
        from motor import producao
        from motor.memoria import Memoria
        from motor.base import saida
        producao.fichas(Memoria(a.hid), saida(a.hid)); return 0
    if a.cmd == 'trilha':
        from motor import pipeline
        print(pipeline.trilha(a.hid, a.busca)); return 0
    if a.cmd == 'refazer':
        from motor import diretor, producao, render
        diretor.dirigir(a.hid, so=[a.cena], refazer=True)
        rc = producao.produzir(a.hid, [a.cena], a.video, a.aprovado, refazer=True)
        if rc == 0:
            render.renderizar(a.hid, (a.video or 'camera').replace('ambos', 'agnes,kling').split(','), [a.cena])
        return rc
    if a.cmd == 'tudo':
        from motor import pipeline
        return pipeline.tudo(a.hid)
    if a.cmd == 'status':
        from motor.memoria import Memoria
        print(json.dumps(Memoria(a.hid).estado(), ensure_ascii=False, indent=1)); return 0


if __name__ == '__main__':
    sys.exit(main())
