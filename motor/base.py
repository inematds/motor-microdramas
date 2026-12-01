"""Base comum: configuração, caminhos, LLM pela assinatura (claude -p), JSON robusto, log."""
import json, os, re, subprocess, time
from datetime import datetime
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
HIST = RAIZ / 'historias'
SKILLS = RAIZ / 'skills'
LOGS = RAIZ / 'logs'


def cfg():
    return yaml.safe_load((RAIZ / 'config.yaml').read_text())


def saida(hid=None):
    base = Path(os.path.expanduser(cfg()['saida']))
    p = base / hid if hid else base
    p.mkdir(parents=True, exist_ok=True)
    return p


def log(msg, hid=None):
    LOGS.mkdir(exist_ok=True)
    linha = f'{datetime.now():%Y-%m-%d %H:%M:%S} {hid or "-"} {msg}'
    print(linha, flush=True)
    with open(LOGS / 'motor.log', 'a') as f:
        f.write(linha + '\n')


def skill(nome):
    """O texto da skill vira parte do prompt: a regra mora num arquivo só."""
    return (SKILLS / nome / 'SKILL.md').read_text()


def extrair_json(txt):
    """O modelo às vezes embrulha em ``` ou fala antes. Pega o primeiro objeto/lista JSON válido."""
    m = re.search(r'```(?:json)?\s*(.+?)```', txt, re.S)
    if m:
        txt = m.group(1)
    for abre, fecha in (('{', '}'), ('[', ']')):
        i, j = txt.find(abre), txt.rfind(fecha)
        if i != -1 and j > i:
            try:
                return json.loads(txt[i:j + 1])
            except json.JSONDecodeError:
                continue
    raise ValueError('sem JSON na resposta: ' + txt[:300])


def llm(prompt, tentativas=3, modelo=None):
    """claude -p pela assinatura. Devolve texto. Nunca API."""
    c = cfg()['llm']
    cmd = [c['comando'], '-p', '--model', modelo or c['modelo'], '--output-format', 'text']
    erro = None
    for t in range(tentativas):
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=c['timeout_s'])
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout
            erro = (r.stderr or r.stdout)[-400:]
        except subprocess.TimeoutExpired:
            erro = 'timeout'
        time.sleep(5 * (t + 1))
    raise RuntimeError(f'claude -p falhou: {erro}')


def llm_json(prompt, tentativas=3, modelo=None):
    ultimo = None
    for t in range(tentativas):
        txt = llm(prompt + '\n\nResponda SOMENTE com JSON válido, sem comentários.', modelo=modelo)
        try:
            return extrair_json(txt)
        except ValueError as e:
            ultimo = e
    raise ultimo


def ler(p, padrao=None):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else padrao


def gravar(p, dados):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    import os, threading
    tmp = p.with_name(f'.{p.name}.{os.getpid()}.{threading.get_ident()}.tmp')   # nome único: threads não se atropelam
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=2))
    tmp.replace(p)   # escrita atômica: um processo morto não deixa JSON pela metade
