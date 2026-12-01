"""Movimento de câmera em código (ffmpeg) sobre uma imagem parada. Grátis, determinístico.

Não é "filme em código" desenhado por programa: é pan/zoom sobre as imagens geradas (modo manhua animado).
"""
import subprocess
from pathlib import Path

MOV = {
    'push-in':       ("1+0.16*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    'pull-out':      ("1.16-0.16*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    'pan-left':      ("1.14", "(iw-iw/zoom)*(1-on/{N})", "ih/2-(ih/zoom/2)"),
    'pan-right':     ("1.14", "(iw-iw/zoom)*on/{N}", "ih/2-(ih/zoom/2)"),
    'tilt-up':       ("1.14", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/{N})"),
    'static-breath': ("1.03+0.025*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    'shake':         ("1.08", "iw/2-(iw/zoom/2)+10*sin(on*1.9)*max(0,1-on/12)",
                      "ih/2-(ih/zoom/2)+10*cos(on*2.3)*max(0,1-on/12)"),
}


def clipe_de_imagem(img, dest, seg, movimento='static-breath', w=1080, h=1920, fps=30):
    N = max(1, int(round(seg * fps)))
    z, x, y = MOV.get(movimento, MOV['static-breath'])
    z, x, y = (s.format(N=N) for s in (z, x, y))
    vf = (f"scale={w * 2}:{h * 2}:force_original_aspect_ratio=increase,crop={w * 2}:{h * 2},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={w}x{h}:fps={fps},format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', str(img), '-vf', vf,
                    '-frames:v', str(N), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', str(dest)],
                   check=True)
    return dest


def ajustar_clipe(src, dest, seg, w=1080, h=1920, fps=30):
    """Clipe animado (Agnes/Kling) no tamanho e na duração do plano: corta, ou desacelera até 1,4× e
    congela o último quadro."""
    from .vozes import dur
    d = dur(src) or seg
    lento = min(1.4, max(1.0, seg / d))
    falta = max(0.0, seg - d * lento)
    vf = (f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setpts={lento:.3f}*PTS,"
          f"fps={fps},tpad=stop_mode=clone:stop_duration={falta + 0.1:.2f},format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-an', '-vf', vf, '-t', f'{seg:.3f}',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', str(dest)], check=True)
    return dest
