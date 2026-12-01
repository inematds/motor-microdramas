"""Controle (08): continuidade, segredos e retenção — por regra, sem opinião de LLM.

Sai 0 se não há ERRO; avisos não barram. Grava historias/<id>/verificacao.json.
"""
from .base import gravar, log
from .memoria import Memoria

PALAVRAS_MAX = 18


def checar(m):
    erros, avisos = [], []
    pers = {p['id']: p for p in m.ler('personagens', [])}
    cen = {c['id'] for c in m.ler('universo', {}).get('cenarios', [])}
    segs = {s['id'] for s in m.ler('segredos', [])}
    arco = {b['cena']: b for b in m.ler('arco', [])}
    cenas = m.ler('cenas', [])

    if not cenas:
        return ['sem cenas'], []
    nums = [c['cena'] for c in cenas]
    if nums != sorted(nums) or len(set(nums)) != len(nums):
        erros.append(f'cenas fora de ordem ou repetidas: {nums}')
    if arco and set(arco) - set(nums):
        avisos.append(f'cenas do arco ainda não escritas: {sorted(set(arco) - set(nums))}')

    anterior_val = None
    for c in cenas:
        n = c['cena']
        # continuidade: local e personagens existem
        if c.get('local') not in cen:
            erros.append(f'cena {n}: local "{c.get("local")}" não está no universo')
        for pid in c.get('personagens', []):
            if pid not in pers:
                erros.append(f'cena {n}: personagem "{pid}" não existe')
        for f in c.get('falas', []):
            pid = f.get('personagem')
            if f['tipo'] in ('fala', 'pensamento'):
                if pid not in pers:
                    erros.append(f'cena {n}: fala de "{pid}" que não existe')
                    continue
                if pid not in c.get('personagens', []):
                    erros.append(f'cena {n}: {pid} fala mas não está na cena')
                if f['tipo'] == 'fala' and pers[pid].get('mudo'):
                    erros.append(f'cena {n}: {pid} fala em voz alta, mas é mudo pela regra do universo')
                if f['tipo'] == 'fala' and not pers[pid].get('voz'):
                    erros.append(f'cena {n}: {pid} fala em voz alta mas não tem voz (regra do universo)')
                if f['tipo'] == 'pensamento' and not (pers[pid].get('voz')):
                    erros.append(f'cena {n}: pensamento de {pid} sem voz para o público ouvir')
            if len(f['texto'].split()) > PALAVRAS_MAX:
                avisos.append(f'cena {n}: fala longa ({len(f["texto"].split())} palavras): "{f["texto"][:40]}…"')
        # SEGREDOS: ninguém age sobre o que não sabe
        for u in c.get('usa_segredos', []):
            if u['segredo'] not in segs:
                erros.append(f'cena {n}: segredo "{u["segredo"]}" não existe em segredos.json')
                continue
            sabem = m.quem_sabe(u['segredo'], n)
            na_cena = {p for r in c.get('revela', []) if r['segredo'] == u['segredo'] for p in r.get('para', [])}
            if u['personagem'] not in sabem and u['personagem'] in na_cena:
                avisos.append(f'cena {n}: {u["personagem"]} descobre "{u["segredo"]}" e usa na mesma cena '
                              f'(confira se a revelação vem antes do uso nas falas)')
            elif u['personagem'] not in sabem:
                erros.append(f'cena {n}: {u["personagem"]} usa o segredo "{u["segredo"]}" sem saber '
                             f'(sabem antes da cena {n}: {sorted(sabem)})')
        for r in c.get('revela', []):
            if r['segredo'] not in segs:
                erros.append(f'cena {n}: revela segredo inexistente "{r["segredo"]}"')
        # retenção
        if not c.get('gancho'):
            erros.append(f'cena {n}: sem gancho')
        v = c.get('valencia')
        if v and v == anterior_val:
            avisos.append(f'cena {n}: valência repetida ({v}) — "toda batida vira"')
        anterior_val = v

    if not any(c.get('humor') for c in cenas):
        avisos.append('nenhuma cena com humor')
    if not any(c.get('usa_segredos') for c in cenas):
        avisos.append('nenhuma cena usa segredo: a assimetria de informação não está trabalhando')
    return erros, avisos


def rodar(hid):
    m = Memoria(hid)
    erros, avisos = checar(m)
    gravar(m.dir / 'verificacao.json', {'erros': erros, 'avisos': avisos})
    for e in erros:
        print('ERRO ', e)
    for a in avisos:
        print('aviso', a)
    log(f'verificar: {len(erros)} erros, {len(avisos)} avisos', hid)
    m.estado_passo('verificar', 'ok' if not erros else 'erro', erros=len(erros))
    return 1 if erros else 0
