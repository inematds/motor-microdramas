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


# ---------------- modo estúdio ----------------

def _estudio(mundo, monkeypatch):
    from motor import estudio
    m, out = mundo
    def voz_falsa(texto, papel, dest, tentativas=3, ajuste=None):
        f = int(300 + 400 * (ajuste or {}).get('exaggeration', 0.5))     # tom diferente por modo
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'sine=f={f}:d=1', '-ar', '24000',
                        str(dest)], check=True)
        return 1.0
    monkeypatch.setattr(producao.vozes, 'falar', voz_falsa)
    monkeypatch.setattr(estudio, 'llm', lambda prompt, **k: 'a darker night version of the shot, she looks at the door')
    producao.produzir('t', video='camera')
    return estudio, m, out / 't'


def test_estudio_takes_guarda_original_e_escolhe(mundo, monkeypatch):
    estudio, m, base = _estudio(mundo, monkeypatch)
    orig = _md5(base / 'imagens' / 'c01p01.png')
    novos = estudio.takes_imagem('t', 'c01p01', 2, prompt='outra coisa')
    assert novos == ['img-1.png', 'img-2.png']
    assert estudio.takes_de('t', 'c01p01') == ['img-0.png', 'img-1.png', 'img-2.png']
    assert _md5(base / 'takes' / 'c01p01' / 'img-0.png') == orig          # a imagem antiga não se perde
    estudio.escolher('t', 'c01p01', 'img-2.png')
    assert _md5(base / 'imagens' / 'c01p01.png') == _md5(base / 'takes' / 'c01p01' / 'img-2.png')
    e = estudio.ler_estudio('t')
    assert e['planos']['c01p01']['escolhido'] == 'img-2.png' and e['sujas'] == [1]
    with pytest.raises(FileNotFoundError):
        estudio.escolher('t', 'c01p01', '../../imagens/c02p01.png')


def test_estudio_render_so_das_sujas(mundo, monkeypatch):
    estudio, m, base = _estudio(mundo, monkeypatch)
    render.renderizar('t', ['camera'])
    h = {n: _md5(base / 'cenas' / f'{n:02d}.camera.mp4') for n in (1, 2, 3)}
    estudio.takes_imagem('t', 'c03p01', 1, prompt='nova')
    estudio.escolher('t', 'c03p01', 'img-1.png')
    estudio.renderizar_sujas('t')
    h2 = {n: _md5(base / 'cenas' / f'{n:02d}.camera.mp4') for n in (1, 2, 3)}
    assert h2[1] == h[1] and h2[2] == h[2] and h2[3] != h[3]
    assert estudio.ler_estudio('t')['sujas'] == []


def test_estudio_voz_em_dois_tons(mundo, monkeypatch):
    estudio, m, base = _estudio(mundo, monkeypatch)
    novos = estudio.takes_voz('t', 'c01f00', ['educada', 'contida'])
    assert novos == ['voz-educada.wav', 'voz-contida.wav']
    t = base / 'takes' / 'c01f00'
    assert (t / 'voz-original.wav').exists() and _md5(t / 'voz-educada.wav') != _md5(t / 'voz-contida.wav')
    estudio.escolher('t', 'c01f00', 'voz-contida.wav')
    assert _md5(base / 'vozes' / 'c01f00.wav') == _md5(t / 'voz-contida.wav')
    with pytest.raises(KeyError):
        estudio.takes_voz('t', 'c01f00', ['inexistente'])


def test_estudio_notas_refazem_so_o_anotado(mundo, monkeypatch):
    estudio, m, base = _estudio(mundo, monkeypatch)
    estudio.anotar('t', 'c02p01', 'mais escuro, ela olhando para a porta')
    estudio.anotar('t', 'c02f00', 'como se segurasse o choro')
    assert estudio.modo_da_nota('como se segurasse o choro') == 'contida'
    feitos = dict(estudio.refazer_notas('t'))
    assert feitos == {'c02p01': ['img-1.png'], 'c02f00': ['voz-contida.wav']}
    assert estudio.takes_de('t', 'c01p01') == []                          # o resto não mexe
    assert estudio.notas_abertas('t') == []
    estudio.anotar('t', 'c02p01', '')
    assert 'nota' not in estudio.ler_estudio('t')['planos']['c02p01']


def test_estudio_fila_da_noite(mundo, monkeypatch):
    estudio, m, base = _estudio(mundo, monkeypatch)
    monkeypatch.setattr(estudio.pv, 'agnes_video', lambda dest, img, mov, seg: (Path(dest).write_bytes(b'v'), dest)[1])
    estudio.aprovar('t', 'c02p03')                                        # só um aprovado → a fila só olha ele
    itens = estudio.noite('t', 2, seco=True)
    assert [(i['tipo'], i['alvo']) for i in itens] == [('imagem', 'c02p03'), ('video', 'c02p03')]
    estudio.noite('t', 2)
    f = estudio.ler_estudio('t')['fila']
    assert f['feitos'] == f['total'] == 2 and not f['rodando'] and not f['falhas']
    assert estudio.takes_de('t', 'c02p03') == ['img-0.png', 'img-1.png', 'img-2.png', 'vid-agnes-1.mp4', 'vid-agnes-2.mp4']
    assert estudio.pendentes('t') == []


def test_painel_api_e_caminho_fechado(mundo, monkeypatch):
    import threading, urllib.request, urllib.error
    from motor import painel
    estudio, m, base = _estudio(mundo, monkeypatch)
    monkeypatch.setattr(painel, 'HIST', m.dir.parent)
    srv = painel.ThreadingHTTPServer(('127.0.0.1', 0), painel.Painel)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_address[1]}'
    try:
        assert [h['hid'] for h in json.loads(urllib.request.urlopen(url + '/api/historias').read())] == ['t']
        h = json.loads(urllib.request.urlopen(url + '/api/h/t').read())
        assert h['episodios'] == [[1, 2], [3]] and len(h['cenas'][0]['planos']) == 3
        assert h['cenas'][0]['planos'][0]['fala']['texto'] == 'fala 1'
        assert urllib.request.urlopen(url + h['cenas'][0]['planos'][0]['imagem']).status == 200
        assert b'<title>' in urllib.request.urlopen(url + '/').read()
        r = urllib.request.Request(url + '/api/h/t/nota', data=json.dumps({'alvo': 'c01p02', 'texto': 'mais perto'}).encode(),
                                   headers={'Content-Type': 'application/json'})
        urllib.request.urlopen(r)
        assert estudio.ler_estudio('t')['planos']['c01p02']['nota'] == 'mais perto'
        for ruim in ('/midia/t/..%2F..%2Fetc%2Fpasswd', '/midia/outra/x.png', '/api/h/../t'):
            with pytest.raises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(url + ruim)
            assert e.value.code in (403, 404)
        r = urllib.request.Request(url + '/api/h/t/aprovar', data=b'{"alvo":"c01p01"}',
                                   headers={'Origin': 'http://site-estranho.com'})
        with pytest.raises(urllib.error.HTTPError) as e:
            urllib.request.urlopen(r)
        assert e.value.code == 403
    finally:
        srv.shutdown()


def test_voz_longa_demais_e_refeita(monkeypatch, tmp_path):
    """Chatterbox que divaga (8 palavras em 18 s, medido 02/12/2026) não passa; a 2ª tentativa normal passa."""
    tentativas = []
    def job(texto, nome, ref, dest, ajuste=None):
        d = 18 if not tentativas else 4
        tentativas.append(d)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'sine=f=300:d={d}', '-ar', '24000',
                        str(dest)], check=True)
    monkeypatch.setattr(vozes, '_job', job)
    monkeypatch.setattr(vozes, 'ref_de', lambda n: tmp_path / 'ref.wav')
    monkeypatch.setattr(vozes.time, 'sleep', lambda s: None)
    d = vozes.falar('Ainda acordada, moça? Isso aqui não é hotel.', 'feminina_1', tmp_path / 'f.wav')
    assert tentativas == [18, 4] and 3.9 < d < 4.1
