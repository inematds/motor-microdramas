"""Testes sem rede e sem GPU: provedores e vozes trocados por falsos.

  python3 -m pytest tests -q
"""
import hashlib, json, subprocess
from pathlib import Path

import pytest

from motor import base, memoria, producao, render, verificar, vozes


def _md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


@pytest.fixture
def mundo(tmp_path, monkeypatch):
    hist = tmp_path / 'historias'
    out = tmp_path / 'out'
    monkeypatch.setattr(memoria, 'HIST', hist)
    monkeypatch.setattr(base, 'HIST', hist)
    monkeypatch.setattr(base, 'LOGS', tmp_path / 'logs')   # não suja logs/motor.log
    c = base.cfg()
    c['saida'] = str(out)
    for mod in (base, producao, render):
        monkeypatch.setattr(mod, 'cfg', lambda c=c: c)
    m = memoria.Memoria('t')
    m.salvar('premissa', {'titulo': 'Teste', 'id': 't'})
    m.salvar('universo', {'regras': [], 'cenarios': [{'id': 'quarto', 'nome': 'Quarto', 'prompt_visual': 'room'}]})
    m.salvar('personagens', [
        {'id': 'ana', 'nome': 'Ana', 'voz': 'feminina_1', 'prompt_visual': 'woman', 'mudo': False},
        {'id': 'beto', 'nome': 'Beto', 'voz': 'masculina_2', 'prompt_visual': 'man', 'mudo': False},
        {'id': 'avo', 'nome': 'Avô', 'voz': 'masculina_1', 'prompt_visual': 'old man', 'mudo': True}])
    m.salvar('segredos', [{'id': 'cofre', 'descricao': 'senha', 'sabem_desde_inicio': ['avo'],
                           'revelado_a': [{'personagem': 'ana', 'cena': 1}]}])
    cenas = []
    for n in (1, 2, 3):
        cenas.append({'cena': n, 'local': 'quarto', 'personagens': ['ana', 'beto', 'avo'], 'objetivo': f'o{n}',
                      'valencia': '+-'[n % 2], 'gancho': 'g', 'humor': n == 1,
                      'falas': [{'tipo': 'fala', 'personagem': 'ana', 'texto': f'fala {n}'},
                                {'tipo': 'pensamento', 'personagem': 'avo', 'texto': f'penso {n}'}],
                      'usa_segredos': [{'personagem': 'ana', 'segredo': 'cofre'}] if n == 2 else [],
                      'revela': []})
    m.salvar('cenas', cenas)
    m.salvar('timeline', [{'cena': c['cena'], 'acontece': c['objetivo'], 'revela': []} for c in cenas])
    for n in (1, 2, 3):
        base.gravar(m.dir / 'cenas' / f'{n:02d}.planos.json', {
            'cena': n, 'local': 'quarto', 'chave': n == 2, 'fim_de_episodio': n == 2,
            'planos': [{'id': f'c{n:02d}p01', 'tipo': 'fala', 'fala': 0, 'personagens': ['ana'], 'prompt': 'x',
                        'movimento': 'push-in'},
                       {'id': f'c{n:02d}p02', 'tipo': 'pensamento', 'fala': 1, 'personagens': ['avo'], 'prompt': 'y',
                        'movimento': 'static-breath'},
                       {'id': f'c{n:02d}p03', 'tipo': 'reacao', 'fala': None, 'personagens': ['beto'], 'prompt': 'z',
                        'movimento': 'shake', 'animar': n == 2}]})
    # falsos: imagem colorida por prompt, voz = tom de 1 s
    def img_falsa(dest, prompt, refs=None, **k):
        cor = '0x' + hashlib.md5(prompt.encode()).hexdigest()[:6]
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=c={cor}:s=360x640',
                        '-frames:v', '1', str(dest)], check=True)
        return dest
    def voz_falsa(texto, papel, dest, tentativas=3):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'sine=f=300:d=1', '-ar', '24000',
                        str(dest)], check=True)
        return 1.0
    monkeypatch.setattr(producao.pv, 'agnes_imagem', img_falsa)
    monkeypatch.setattr(producao.vozes, 'falar', voz_falsa)
    return m, out


def test_segredos_barra_quem_nao_sabe(mundo):
    m, _ = mundo
    assert verificar.rodar('t') == 0          # ana usa "cofre" na cena 2; foi revelado a ela na cena 1
    cenas = m.ler('cenas')
    cenas[0]['usa_segredos'] = [{'personagem': 'beto', 'segredo': 'cofre'}]
    m.salvar('cenas', cenas)
    verificar.rodar('t')
    erros = json.loads((m.dir / 'verificacao.json').read_text())['erros']
    assert any('beto usa o segredo "cofre" sem saber' in e for e in erros)


def test_mudo_nao_fala(mundo):
    m, _ = mundo
    cenas = m.ler('cenas')
    cenas[2]['falas'].append({'tipo': 'fala', 'personagem': 'avo', 'texto': 'oi'})
    m.salvar('cenas', cenas)
    verificar.rodar('t')
    erros = json.loads((m.dir / 'verificacao.json').read_text())['erros']
    assert any('avo fala em voz alta, mas é mudo' in e for e in erros)


def test_retomada_pula_o_que_existe(mundo):
    m, out = mundo
    assert producao.produzir('t', video='camera') == 0
    img = out / 't' / 'imagens' / 'c01p01.png'
    antes = img.stat().st_mtime_ns
    assert producao.produzir('t', video='camera') == 0
    assert img.stat().st_mtime_ns == antes
    assert m.cena_ok(3, 'vozes')


def test_refazer_cena_unica_e_episodios(mundo):
    m, out = mundo
    producao.produzir('t', video='camera')
    r = render.renderizar('t', ['camera'])
    assert [e['cenas'] for e in r['camera']['episodios']] == [[1, 2], [3]]
    cenas_dir = out / 't' / 'cenas'
    h = {n: _md5(cenas_dir / f'{n:02d}.camera.mp4') for n in (1, 2, 3)}
    # muda o prompt só da cena 2 e refaz
    d = base.ler(m.dir / 'cenas' / '02.planos.json')
    d['planos'][0]['prompt'] = 'outro'
    base.gravar(m.dir / 'cenas' / '02.planos.json', d)
    producao.produzir('t', so=[2], video='camera', refazer=True)
    render.renderizar('t', ['camera'], so=[2])
    h2 = {n: _md5(cenas_dir / f'{n:02d}.camera.mp4') for n in (1, 2, 3)}
    assert h2[1] == h[1] and h2[3] == h[3] and h2[2] != h[2]


def test_pensamento_soa_diferente(mundo):
    m, out = mundo
    producao.produzir('t', video='camera')
    fala, pensa = out / 't' / 'vozes' / 'c01f00.wav', out / 't' / 'vozes' / 'c01f01.wav'
    assert _md5(fala) != _md5(pensa)          # mesma entrada falsa, o filtro de pensamento muda o som
    ass = render.ASS_CAB
    assert 'Style: Pensa' in ass and ',1,1,0,0,' in ass.split('Style: Pensa')[1].split('\n')[0]  # itálico


def test_estado_aguenta_threads(mundo):
    """A produção grava o estado.json de várias threads ao mesmo tempo (vozes + Agnes + Kling)."""
    from concurrent.futures import ThreadPoolExecutor
    m, _ = mundo
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda i: m.estado_cena(i, 'vozes', 'ok'), range(40)))
    assert len(m.estado()['cenas']) == 40


def test_instalacao_nova_tem_todas_as_vozes():
    """Numa máquina nova só existem as refs que `motor.py vozes` cria (Edge): todo papel tem de apontar para uma delas."""
    c = base.cfg()['vozes']
    faltam = [p for p, ref in c['papeis'].items() if ref not in c['edge']]
    assert not faltam, f'papéis sem ref criável: {faltam}'
