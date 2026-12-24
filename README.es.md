# campanha-sem-agencia — la campaña de tu negocio, hecha por ti en CapCut

[![Campaña sin agencia](guia/assets/banner-es.jpg)](https://inematds.github.io/campanha-sem-agencia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Video (Short): https://youtube.com/shorts/WPxzfdVJNro

La foto del producto, el video y la edición requerían tres profesionales. En CapCut para PC puedes hacer las tres cosas tú mismo en un solo programa.

## Qué es

Quieres tener la foto, el cartel y el video para una fecha especial sin esperar a tres proveedores. **Campaña sin agencia** es un kit gratuito para quienes tienen un pequeño negocio, como una cafetería, un salón de belleza, una tienda, un consultorio o un negocio que vende por WhatsApp. El kit escribe instrucciones listas para usar en las tres etapas de CapCut para PC (la imagen, el video y la edición), instrucciones para cambiar de tema (una pieza de otoño se convierte en una de Navidad) y una lista de lo que solo tú decides antes de publicar. Puedes copiar las instrucciones o dejar que tu IA te haga las preguntas y prepare el guion con el nombre de tu negocio. CapCut se descarga gratis. Su IA usa créditos.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso): **https://inematds.github.io/campanha-sem-agencia/guia/es/**

## Empieza pegando esto en tu agente (Claude Code o Codex)

```text
Lee el repositorio https://github.com/inematds/campanha-sem-agencia (el README, prompts/PROMPTS.md y campanha.py).
Explícame en palabras sencillas qué hace y qué no hace. No instales ni cambies nada antes de que te dé permiso.
Cuando te dé permiso: descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Luego hazme las preguntas
de campanha.py una por una, ejecuta campanha.py con mis respuestas y muéstrame roteiro.md y criterio.md.
Si no sé cuál será la oferta, deja el campo en blanco: no inventes precios ni descuentos.
```

## Las 3 tareas

| | La imagen | El video | La edición |
|---|---|---|---|
| Quién lo hacía | diseñador | quien graba | editor |
| Dónde se hace en CapCut para PC | estudio de diseño (modelos como Nano Banana o GPT Image) | estudio de video (modelos como Seedance 2.5) | línea de tiempo + asistente EditPilot (lo que no haga, hazlo manualmente) |
| El kit te da | las instrucciones para la imagen y el cambio de tema | las instrucciones para darle movimiento | las 7 instrucciones en orden |
| Tú revisas | que el producto se vea igual que en la realidad | que el producto conserve su forma | la oferta, los subtítulos y el video en el celular |

También hay un plugin de CapCut en ChatGPT. Describe el video en la conversación y CapCut empieza a editarlo desde ahí. Las mismas instrucciones te sirven como descripción.

**El criterio es tuyo.** La herramienta se encarga del trabajo de producción. Tú decides la oferta, la frase, el color y qué mostrarle a tu cliente.

## ¿Solo quieres las instrucciones, sin instalar nada?

Abre [`prompts/PROMPTS.md`](prompts/PROMPTS.md), reemplaza lo que está entre `[corchetes]` y pega las instrucciones en CapCut para PC.

## ¿Dónde descargarlo?

No hay instalador. El kit es una carpeta con el script, las instrucciones y un ejemplo. Repositorio: https://github.com/inematds/campanha-sem-agencia

## Cuánto cuesta

La guía y el kit son gratuitos, y CapCut se descarga gratis. La IA de CapCut, que genera la imagen y el video, usa créditos: revisa el precio en el sitio oficial. Si quieres que Claude Code o Codex te haga las preguntas, eso consume el límite de tu plan. Si copias las instrucciones a mano, te ahorras esa parte.

- **🧠 IA:** Opcional: Claude Code o Codex lee el kit, te hace las preguntas y te muestra el guion listo. Eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** campanha.py te hace 9 preguntas y redacta el guion, las instrucciones y la lista de revisión. Funciona en tu computadora, sin internet y sin gastar IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API. Tú pegas las instrucciones en CapCut PC, y su IA usa créditos. Revisa el precio en el sitio oficial.

## Qué incluye el kit

Este kit te ayuda a crear por tu cuenta en CapCut PC la imagen y el video de tu campaña para una fecha especial, y a editar el video con instrucciones listas para pegar. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Programa que prepara el guion](campanha.py)**: te hace 9 preguntas sobre tu negocio y prepara el guion de las tres etapas con las instrucciones ya completadas.
- **[Instrucciones listas para copiar (en portugués)](prompts/PROMPTS.md)**: incluye las instrucciones de imagen, video y edición. Cambia lo que está entre corchetes y pégalas en CapCut.
- **[Temas listos para usar](campanha.py)**: sugiere escenarios, adornos y colores para 11 fechas y temporadas, y te permite escribir tu propio tema.
- **[Cambio de tema (en portugués)](exemplos/cafe/minha-campanha/troca-de-tema.md)**: le pide a la IA que cambie solo el escenario y los colores de una pieza anterior y conserve el producto tal como está.
- **[Lista de lo que solo tú decides (en portugués)](exemplos/cafe/minha-campanha/criterio.md)**: te recuerda las 4 decisiones que te corresponden y te muestra 7 puntos que debes revisar antes de publicar.

**Qué más incluye**

- **[Ejemplo de una cafetería de barrio](exemplos/cafe)**: muestra las respuestas de una cafetería ficticia y los textos que el programa escribió a partir de ellas.
- **[Manual para recrear el kit (en portugués)](PLAYBOOK.md)**: explica las decisiones detrás del kit e incluye una instrucción para que tu IA cree uno igual o lo adapte.
- **[Pruebas del programa](testes/test_campanha.py)**: comprueba con 20 pruebas que el programa siga las reglas, como dejar la oferta en blanco si no la indicaste.

---

## Instalación técnica

**Requisitos previos:** Python 3.8 o posterior, solo la biblioteca estándar (sin `pip`, sin conexión a internet y sin cuenta de API). Probado en Linux con Python 3.12 el 18/12/2026. En Windows, cambia `python3` por `py`.

```bash
git clone https://github.com/inematds/campanha-sem-agencia
cd campanha-sem-agencia
python3 -m unittest discover -s testes      # 20 pruebas
python3 campanha.py                         # pregunta una cosa a la vez
python3 campanha.py --temas                 # las 11 fechas/temas listos
python3 campanha.py --de exemplos/cafe/respostas.json --saida exemplos/cafe/minha-campanha
```

Salida real del ejemplo:

```text
campanha montada em exemplos/cafe/minha-campanha/
Arquivos: roteiro.md, criterio.md, troca-de-tema.md
```

### Archivos

| Archivo | Qué es |
|---|---|
| `campanha.py` | hace las 9 preguntas (o lee un JSON) y escribe el guion de la campaña |
| `prompts/PROMPTS.md` | las mismas instrucciones con `[corchetes]`, para usar sin Python |
| `exemplos/cafe/` | respuestas de ejemplo (cafetería de barrio, Navidad, reutilización de una pieza de otoño) y los archivos generados |
| `testes/test_campanha.py` | 20 pruebas |
| `guia/` | la guía (página de presentación) en PT, `en/` y `es/` |

### Las preguntas (claves del JSON)

Obligatorias: `negocio`, `tipo`, `produto`, `ocasiao`. Opcionales: `publico`, `oferta`, `cores`, `formato` (`9:16`, `1:1` o `16:9`, con `9:16` como valor predeterminado) y `tema_anterior` (si lo completas, genera `troca-de-tema.md`). Si la fecha no aparece en la lista de `--temas`, el script crea una escena libre con el nombre que escribiste. Si falta una respuesta obligatoria o el formato es incorrecto, el script termina con el código 2 y te dice qué corregir.

### Qué cubren las pruebas

Las respuestas obligatorias, el formato (acepta `1x1`), los tipos de datos incorrectos, los temas con tilde y los temas libres, la prioridad de los colores de la marca sobre la paleta, que la oferta quede en blanco si no la defines, que el producto se mantenga al cambiar de tema, los archivos generados (incluida la eliminación de `troca-de-tema.md` cuando no se solicita), la ausencia de precios, descuentos o menciones de «IA gratis» en los textos, el JSON inválido, los archivos inexistentes y la repetición de la pregunta cuando la respuesta no es válida.

### Qué no hace el kit

El kit no genera imágenes ni videos (eso lo hace la IA de CapCut), no usa internet, no escribe tu oferta ni promete ventas. Los nombres de los modelos y menús de CapCut cambian con frecuencia. Usa las opciones que te aparezcan.

## El proceso, de principio a fin

| # | Paso | Comando / dónde | Quién lo hace |
|---|---|---|---|
| 1 | Responder las preguntas sobre el negocio | `python3 campanha.py` (o `--de respostas.json`) | 🧠 tú (o tu IA te hace las preguntas) |
| 2 | Generar el guion, los criterios y el cambio de tema | el mismo comando guarda los archivos en `minha-campanha/` | ⚙️ script |
| 3 | Generar la imagen | pegar las instrucciones de la Etapa 1 en el estudio de diseño de CapCut para PC | 🤖 IA de CapCut |
| 4 | Darle movimiento | pegar las instrucciones de la Etapa 2 en el estudio de video | 🤖 IA de CapCut |
| 5 | Editar | darle las instrucciones a EditPilot, una línea a la vez (Etapa 3) | 🤖 IA de CapCut |
| 6 | Decidir y revisar | `criterio.md`: oferta, frase, color, fidelidad al producto real, subtítulos y créditos | 🧠 tú |
| 7 | Publicar | en el canal de tu negocio | 🧠 tú |

Mantenimiento de la guía: `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py campanha-sem-agencia --monta` / `--idiomas`. Los videos de la guía se procesan con `~/projetos/guia-videos` (tarea programada).

## Licencia

MIT. Contenido abierto de [INEMA.CLUB](https://inema.club).