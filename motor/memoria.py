"""Memória narrativa: um JSON por assunto, em historias/<id>/. É ela que garante a continuidade,
não o tamanho do contexto da LLM.

  universo.json         regras daquele universo
  personagens.json      aparência, personalidade, voz, prompt visual
  segredos.json         quem sabe cada informação, e desde que cena
  relacionamentos.json  evolução das relações
  conflitos.json        problemas resolvidos e pendentes
  timeline.json         cronologia (o que aconteceu e o que foi revelado em cada cena)
  cenas.json            cenas, falas, pensamentos e instruções visuais
  estado.json           passo a passo da produção (retomada depois de queda)
"""
import json
import threading
from datetime import datetime

from .base import HIST, gravar, ler

_TRAVA = threading.RLock()   # estado.json é lido-alterado-gravado por várias threads da produção

ARQUIVOS = ['premissa', 'universo', 'personagens', 'segredos', 'relacionamentos',
            'arco', 'conflitos', 'timeline', 'cenas']


class Memoria:
    def __init__(self, hid):
        self.hid = hid
        self.dir = HIST / hid
        self.dir.mkdir(parents=True, exist_ok=True)

    def p(self, nome):
        return self.dir / f'{nome}.json'

    def ler(self, nome, padrao=None):
        return ler(self.p(nome), padrao)

    def salvar(self, nome, dados):
        gravar(self.p(nome), dados)

    # --- estado (retomada) ---
    def estado(self):
        return ler(self.dir / 'estado.json', {'passos': {}, 'cenas': {}})

    def estado_passo(self, passo, status, **extra):
      with _TRAVA:
        e = self.estado()
        e['passos'][passo] = {'status': status, 'em': datetime.now().isoformat(timespec='seconds'), **extra}
        gravar(self.dir / 'estado.json', e)

    def estado_cena(self, n, etapa, status, **extra):
      with _TRAVA:
        e = self.estado()
        e['cenas'].setdefault(str(n), {})[etapa] = {'status': status, **extra}
        gravar(self.dir / 'estado.json', e)

    def cena_ok(self, n, etapa):
        return self.estado()['cenas'].get(str(n), {}).get(etapa, {}).get('status') == 'ok'

    # --- resumo para o prompt (curto: a memória é que é longa) ---
    def resumo(self):
        partes = []
        for nome in ('premissa', 'universo', 'personagens', 'segredos', 'relacionamentos', 'conflitos'):
            d = self.ler(nome)
            if d:
                if nome == 'personagens':
                    d = [{k: v for k, v in x.items() if k not in ('prompt_visual',)} for x in d]
                partes.append(f'## {nome}\n{json.dumps(d, ensure_ascii=False)}')
        tl = self.ler('timeline', [])
        if tl:
            partes.append('## timeline\n' + '\n'.join(f'{t["cena"]}: {t["acontece"]}' for t in tl))
        return '\n\n'.join(partes)

    # --- quem sabe o quê, numa cena ---
    def quem_sabe(self, segredo_id, ate_cena):
        """Personagens que conhecem o segredo ANTES da cena `ate_cena` começar (ou desde o início)."""
        s = next((x for x in self.ler('segredos', []) if x['id'] == segredo_id), None)
        if not s:
            return None
        sabem = set(s.get('sabem_desde_inicio', []))
        for r in s.get('revelado_a', []):
            if r['cena'] < ate_cena:
                sabem.add(r['personagem'])
        for t in self.ler('timeline', []):     # revelações registradas pelas cenas
            if t['cena'] < ate_cena:
                for rv in t.get('revela', []):
                    if rv.get('segredo') == segredo_id:
                        sabem.update(rv.get('para', []))
        return sabem
