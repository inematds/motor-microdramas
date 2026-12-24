# motor-microdramas

[![Motor de microdramas: tu telenovela vertical, sin actores y sin cámara](guia/assets/banner-es.jpg)](https://inematds.github.io/motor-microdramas/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres publicar microdramas, esas telenovelas cortas y adictivas, sin actores, sin cámara y sin
reescribir todo en cada episodio. **motor-microdramas** escribe una historia original con la
fórmula de la retención, guarda todo en una **memoria narrativa** (quién sabe cada secreto, qué ya
pasó) y produce la película vertical y los episodios: imágenes con el mismo rostro en todas las escenas,
una voz para cada personaje, pensamientos que el público escucha y la familia no, subtítulos y música de fondo.

El método tiene nombre: **memoria narrativa**. La IA nunca escribe la historia entera de una vez. Cada
escena lee la memoria, y un verificador frena al personaje que actúa sobre un secreto que todavía no
conoce. Por eso puedes rehacer una escena sin arruinar las demás y crecer de 5 a 60 minutos.

## 📖 Guía de uso

**https://inematds.github.io/motor-microdramas/guia/es/**

🛠️ Construir desde cero: **[PLAYBOOK.md](PLAYBOOK.md) (en portugués)** (de la carpeta vacía a la película, con comandos, prompts y verificaciones).

## Cómo empezar (sin programar)

Abre Claude Code en una carpeta nueva y pega:

> Lee el repositorio https://github.com/inematds/motor-microdramas (el README y el AGENTS.md). Después pregúntame qué tipo de telenovela corta quiero (tema, época, tono) y revisa lo que ya tengo: Claude Code, clave de Agnes, un generador de voz local, cuenta de Kling. En lenguaje sencillo, dime qué falta y cuánto cuesta. No instales ni gastes nada antes de mi sí. Con mi sí: prepara el motor, genera tres premisas y espera a que yo elija; después arma el elenco y muéstrame los retratos antes de producir las escenas. Para Kling, muéstrame antes el número de clips, los créditos y mi saldo, y genera solo después de mi OK.

El piloto "O Patriarca Pisca" (8 min, 4 episodios, versiones Agnes y Kling) está en la guía.

**Qué se mueve en el piloto.** En unos 116 de los 128 planos, la imagen de Agnes queda quieta y un programa mueve la cámara (acerca, aleja, paneo, sacudida): gratis y el rostro no cambia. Video de IA de verdad solo en las 6 escenas clave, en el plano de reacción sin diálogo (5 s cada uno): 6 clips en Agnes (gratis) y los mismos 6 en Kling (180 créditos). Solo en las reacciones, porque los diálogos están doblados y una boca animada no coincidiría con la voz. La misma película sale en tres versiones: solo cámara, Agnes y Kling.

---

## Basado en

El proyecto nació del documento de arquitectura **[Motor de microdramas (PDF)](guia/assets/motor_microdrama.pdf) (en portugués)**: la fórmula narrativa del microdrama, los 8 pasos del motor (premisa → control), la memoria narrativa en archivos y la escena como unidad de producción.

## Cuánto cuesta

La guía y el kit son gratis. Necesitas la suscripción de Claude: el plan Pro cuesta US$ 20 al mes con cobro mensual (verificado el 01/12/2026). Las imágenes y la animación en Agnes son gratis, con clave gratuita. La computadora necesita tarjeta NVIDIA. Solo Kling, opcional, gasta créditos.

- **🧠 IA:** Claude crea premisas, personajes, arco, diálogos y planos de cámara. También rehace imágenes con tus notas. Todo gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Revisión de la historia, movimiento de cámara, subtítulos y montaje de la película. Las voces usan una IA local en tu tarjeta NVIDIA, sin gastar el plan.
- **🔌 Servicio externo:** Agnes: imágenes y animación gratis, con clave gratuita. Edge TTS: voces de referencia, sin clave. Kling: opcional, gasta créditos de tu cuenta.

## Qué incluye el kit

Este kit te ayuda a crear una telenovela corta original en video vertical, sin actores ni cámara, con una memoria que ayuda a que la historia no se contradiga. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Motor de la historia](motor/story.py)**: crea premisas, elenco, secretos y el arco, y escribe una escena a la vez, leyendo antes lo que ya pasó.
- **[Memoria narrativa](motor/memoria.py)**: guarda quién conoce cada secreto, las relaciones, los conflictos y lo que pasó en cada escena.
- **[Verificador de la historia](motor/verificar.py)**: señala quién usa un secreto sin conocerlo, quién habla fuera de la escena y la escena que termina sin gancho.
- **[Director de escenas](motor/diretor.py)**: divide cada escena en planos, con encuadre, movimiento de cámara y la instrucción de cada imagen.
- **[Producción de imágenes, voces y animación](motor/producao.py)**: genera retratos, imágenes y diálogos, y anima solo las escenas clave. Kling, que es de pago, solo se ejecuta con tu aprobación.
- **[Montaje de la película y de los episodios](motor/render.py)**: une imágenes, voces y subtítulos en la película vertical, pone la música si la hay y corta los episodios.
- **[Panel del estudio](motor/painel.py)**: muestra cada plano en el navegador y te deja comparar versiones, cambiar el tono del diálogo y anotar lo que hay que rehacer.

**Lo que viene incluido**

- **[Diez fichas de instrucciones para la IA](skills)**: explican las reglas de cada etapa, de la premisa al montaje, con la fórmula del microdrama.
- **[Ficha de configuración](config.yaml)**: reúne en un solo lugar la duración, el número de escenas, el estilo visual, las voces y el límite de gasto en Kling.
- **[Historia de ejemplo: O Patriarca Pisca](historias/patriarca)**: muestra una historia completa en texto: 6 personajes, secretos, 14 escenas escritas y 128 planos de cámara.
- **[Playbook (en portugués)](PLAYBOOK.md)**: enseña a construir el motor desde cero, con comandos, instrucciones listas para la IA y una verificación por paso.
- **[Pruebas automáticas](tests/test_motor.py)**: revisan 14 puntos del motor, como los secretos, la reanudación y el panel, sin internet ni tarjeta de video.

## El proceso, de principio a fin

🧠 sesión con Nei · ⚙️ script · 🤖 `claude -p` (suscripción)

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Generar 3 premisas originales con la fórmula (protagonista subestimado, ventaja secreta, asimetría de información, villano que escala) | `python3 motor.py premissas --n 3` | 🤖 |
| 2 | Elegir una premisa | `python3 motor.py escolher <premissa> --id <hid>` | 🧠 |
| 3 | Elenco, universo, reglas, secretos y relaciones → memoria narrativa | `python3 motor.py personagens <hid>` | 🤖 |
| 4 | Arco en N escenas: ciclos trampa → reacción → recompensa + nueva amenaza, escenas clave y finales de episodio | `python3 motor.py historia <hid>` | 🤖 |
| 5 | Diálogos y pensamientos, una escena a la vez, leyendo la memoria | `python3 motor.py cenas <hid>` | 🤖 |
| 6 | Verificar continuidad, secretos, reglas del universo y retención (0 errores para seguir) | `python3 motor.py verificar <hid>` | ⚙️ |
| 7 | Dirección: cada escena se convierte en planos con encuadre, movimiento y prompt visual | `python3 motor.py dirigir <hid>` | 🤖 |
| 8 | Voces nuevas (Edge → ref de chatterbox) y retratos/escenarios de referencia; revisar los rostros | `python3 motor.py vozes` · `python3 motor.py fichas <hid>` | ⚙️ 🧠 |
| 9 | Precio de Kling y OK | `python3 motor.py produzir <hid> --video kling --seco` | 🧠 |
| 10 | Producción: imágenes (Agnes), voces (inemavox), animación de las escenas clave (Agnes y/o Kling) | `python3 motor.py produzir <hid> --video ambos --aprovado "<OK>"` | ⚙️ |
| 11 | Música de fondo (inemavox) | `python3 motor.py trilha <hid> --busca "suspense piano"` | ⚙️ |
| 12 | Render: película 9:16 + episodios, una versión por motor para comparar | `python3 motor.py renderizar <hid> --variantes camera,agnes,kling` | ⚙️ |
| 13 | Rehacer solo una escena, si hace falta | `python3 motor.py refazer <hid> --cena N` | ⚙️ |
| 14 | Publicar (yt-pubx; en español por la fila del canal ES) | `yt-pubx publicar …` | 🧠 |

Reanudación: `python3 motor.py tudo <hid>` continúa desde el primer paso pendiente (`historias/<hid>/estado.json`);
todo lo que ya existe se omite, así que una caída solo cuesta el elemento en curso.

### Modo estudio (después del paso 12): elegir, anotar y rehacer solo lo que hace falta

Panel local para dirigir la historia plano a plano. Usa solo los motores anteriores (Agnes, chatterbox local): nada de pago, ningún modelo nuevo.

| # | Paso | Comando | Quién |
|---|---|---|---|
| 15 | Abrir el panel: historias, episodios, reparto, cada plano con sus versiones, diálogos con los tonos, cola, tarjeta gráfica y memoria (se instala como app desde el navegador) | `python3 motor.py painel` → http://127.0.0.1:8790 | 🧠 |
| 16 | Versiones: +2 imágenes de un plano, +2 animaciones de un plano que se anima, el mismo diálogo en 2 tonos (educada, contida, intensa…) | botones del panel, o `motor.py estudio <hid> takes c07p03` · `video c07p03` · `vozes c07f02 --modos educada,contida` | ⚙️ |
| 17 | Elegir la versión (la anterior queda guardada en `takes/`), aprobar el plano, escribir la nota del director ("más oscuro", "conteniendo el llanto") | clic en el panel, o `motor.py estudio <hid> escolher c07p03 img-2.png` · `nota c07p03 "…"` · `aprovar c07p03` | 🧠 |
| 18 | Rehacer solo lo que tiene nota (la nota reescribe el prompt a través de la firma; en el diálogo se convierte en el tono) | `motor.py estudio <hid> notas` | ⚙️ |
| 19 | Cola de la noche: versiones de los planos aprobados (o de todos), animaciones y notas, un ítem por vez, progreso en el panel | `motor.py estudio <hid> noite` (míralo antes con `--seco`) | ⚙️ |
| 20 | Renderizar solo las escenas que tuvieron una elección nueva | `motor.py estudio <hid> render` | ⚙️ |

Archivos del estudio, en `~/projetos/output/motor-microdramas/<hid>/`: `takes/<plano|fala>/` (versiones; `img-0.png` y `voz-original.wav` son las que ya existían) y `estudio.json` (elecciones, notas, aprobaciones, escenas por renderizar, cola).
En la máquina INEMA, la cola de la noche entra en el turno de la tarjeta gráfica: `~/projetos/wifi/scripts/fila-vaga gpu microdrama-noite -- python3 motor.py estudio <hid> noite`.

## Arquitectura

```
StoryEngine  01 premisa → 02 personajes → 03 arco → 04 diálogos           (historias/<id>/*.json)
SceneEngine  05 dirección: planos, cámara, prompt visual                  (historias/<id>/cenas/)
DramaEngine  06 imágenes · voces · animación → 07 render → 08 verificación (~/projetos/output/motor-microdramas/<id>/)
```

| Memoria (`historias/<id>/`) | Contenido |
|---|---|
| `universo.json` | reglas del universo y escenarios |
| `personagens.json` | apariencia, ropa, prompt visual, voz, `mudo` |
| `segredos.json` | quién sabe cada información desde el inicio |
| `relacionamentos.json` | evolución de las relaciones |
| `arco.json` / `conflitos.json` | hitos narrativos, escenas clave, finales de episodio; problemas abiertos y resueltos |
| `timeline.json` | qué pasó y qué se le reveló a quién, escena por escena |
| `cenas.json` | diálogos, pensamientos, `usa_segredos`, `revela`, gancho |
| `estado.json` | paso a paso de la producción (reanudación) |

Los motores se pueden cambiar en `config.yaml` sin tocar la historia: imagen `agnes`; video `camera`
(movimiento por código sobre la imagen, gratis), `agnes` (agnes-video-2.5-flash, gratis) o `kling`
(CLI oficial por la suscripción, gasta créditos); voz `inemavox` (chatterbox local).

## Instalación técnica

Requiere Python 3.12 con `pyyaml` y `pytest`, FFmpeg, `uvx`, Claude Code con sesión iniciada (`claude -p`),
inemavox (TTS local de INEMA, tarjeta NVIDIA) en `config.yaml › vozes.url` (por defecto `localhost:8010`), la clave gratuita de Agnes ([agnes-ai.com/campaign](https://agnes-ai.com/campaign)) en la variable `AGNES_API_KEY` o en un `.env` en la raíz (modelo: `.env.exemplo`) y, para Kling,
la CLI `kling` con sesión iniciada (`kling login`). Esta versión corre en el entorno INEMA; ajusta las rutas para otra máquina.

```bash
python3 -m pytest tests -q          # 14 pruebas, sin red y sin GPU
python3 motor.py premissas --n 3
```

## Roadmap

- Piloto de 5 min (hecho) → 15, 30 y 60 min con la misma memoria.
- Otros idiomas con el traductor central (`inema-traduz`) y la fila del canal en español.
- Elenco con LoRA propia para que el rostro no varíe ni en plano abierto.
- Autonomía AL4/AL5: el motor produce solo, tú verificas; reintentos, cuarentena después de un cambio y
  propuesta semanal de mejora.
- Animación completa (todos los planos), según el costo.

## Licencia

MIT. Las historias y los personajes generados aquí son originales; el motor reproduce la estructura narrativa
del género, no una telenovela existente.
