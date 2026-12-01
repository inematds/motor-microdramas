"""StoryEngine — premissa → personagens → arco → cenas, sempre gravando a memória narrativa.

A IA nunca escreve a história inteira de uma vez: cada cena é escrita lendo só a memória
(universo, personagens, segredos, relacionamentos, conflitos, timeline) e o resumo das anteriores.
"""
import json

from .base import HIST, cfg, gravar, ler, llm_json, log, skill
from .memoria import Memoria


def premissas(n=3, tema=None):
    pedido = f'Gere {n} premissas originais.' + (f' Tema pedido: {tema}.' if tema else '')
    dados = llm_json(skill('criar-premissa') + '\n\n' + pedido)
    if isinstance(dados, dict):
        dados = dados.get('premissas') or list(dados.values())[0]
    destino = HIST / '_premissas' / 'premissas.json'
    gravar(destino, dados)
    log(f'{len(dados)} premissas em {destino}')
    return dados


def escolher(pid, hid=None):
    """Abre uma história a partir de uma premissa escolhida."""
    lista = ler(HIST / '_premissas' / 'premissas.json', [])
    p = next((x for x in lista if x['id'] == pid), None)
    if not p:
        raise SystemExit(f'premissa {pid} não existe; opções: {[x["id"] for x in lista]}')
    m = Memoria(hid or pid)
    m.salvar('premissa', p)
    m.estado_passo('premissa', 'ok')
    return m


def personagens(hid):
    m = Memoria(hid)
    c = cfg()
    vozes = c['vozes']['papeis']
    pedido = (f'Premissa:\n{json.dumps(m.ler("premissa"), ensure_ascii=False)}\n\n'
              f'Papéis de voz disponíveis (use só estes, um papel por personagem que fala, '
              f'sem repetir papel entre personagens que contracenam): {list(vozes)}\n'
              f'Estilo visual: {c["visual"]["estilo"]}.')
    d = llm_json(skill('criar-personagens') + '\n\n' + pedido)
    falam = [p['voz'] for p in d['personagens'] if p.get('voz')]
    if len(falam) != len(set(falam)):   # a LLM repetiu papel: redistribui sem repetir
        livres = [v for v in vozes if v not in falam and v != 'narradora']
        vistos = set()
        for p in d['personagens']:
            if p.get('voz') in vistos:
                g = 'feminina' if p['voz'].startswith('feminina') else 'masculina'
                p['voz'] = next(v for v in livres if v.startswith(g)); livres.remove(p['voz'])
            if p.get('voz'):
                vistos.add(p['voz'])
    for k in ('universo', 'personagens', 'segredos', 'relacionamentos'):
        m.salvar(k, d[k])
    m.estado_passo('personagens', 'ok')
    log(f'{len(d["personagens"])} personagens, {len(d["segredos"])} segredos', hid)
    return d


def arco(hid):
    m = Memoria(hid)
    c = cfg()['historia']
    pedido = (f'Memória:\n{m.resumo()}\n\nDuração-alvo: {c["duracao_alvo_s"]} s em {c["cenas"]} cenas. '
              f'Episódios de ~{c["episodio_alvo_s"]} s cortados do mesmo filme.')
    d = llm_json(skill('criar-historia') + '\n\n' + pedido)
    m.salvar('arco', d['arco'])
    m.salvar('conflitos', d['conflitos'])
    m.estado_passo('arco', 'ok')
    log(f'arco com {len(d["arco"])} batidas', hid)
    return d


def cenas(hid, so=None, refazer=False):
    """Escreve cena a cena. Cada cena lê a memória e as anteriores; grava timeline e conflitos."""
    m = Memoria(hid)
    arco_ = m.ler('arco')
    feitas = {x['cena']: x for x in m.ler('cenas', [])}
    for bat in arco_:
        n = bat['cena']
        if so and n not in so:
            continue
        if n in feitas and not refazer:
            continue
        anteriores = [feitas[k] for k in sorted(feitas) if k < n]
        pedido = (f'Memória:\n{m.resumo()}\n\nCenas anteriores (resumo):\n'
                  + '\n'.join(f'{x["cena"]}. {x["objetivo"]} → gancho: {x["gancho"]}' for x in anteriores[-6:])
                  + f'\n\nEscreva a CENA {n}. Batida do arco: {json.dumps(bat, ensure_ascii=False)}'
                  + f'\nLIMITE: no máximo {max(3, round(bat.get("duracao_s", 20) / 4.5))} falas/pensamentos no total '
                  f'(a cena dura ~{bat.get("duracao_s", 20)} s e cada fala leva ~4,5 s). Respeite: duração é retenção.')
        cena = llm_json(skill('criar-dialogos') + '\n\n' + pedido)
        cena['cena'] = n
        feitas[n] = cena
        m.salvar('cenas', [feitas[k] for k in sorted(feitas)])
        tl = [t for t in m.ler('timeline', []) if t['cena'] != n]
        tl.append({'cena': n, 'acontece': cena['objetivo'], 'revela': cena.get('revela', [])})
        m.salvar('timeline', sorted(tl, key=lambda t: t['cena']))
        log(f'cena {n} escrita ({len(cena.get("falas", []))} falas)', hid)
    m.estado_passo('cenas', 'ok')
