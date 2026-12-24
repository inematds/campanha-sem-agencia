# campanha-sem-agencia — create your own small business campaign in CapCut

[![Campaign without an agency](guia/assets/banner-en.jpg)](https://inematds.github.io/campanha-sem-agencia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Video (Short): https://youtube.com/shorts/WPxzfdVJNro

Shooting a product photo, filming a video and editing it used to take three professionals. With CapCut for PC, you can do all three yourself in one app.

## What it is

You want a product photo, a poster and a video for your next promotion without waiting on three suppliers. **Campaign Without an Agency** is a free kit for small businesses, from cafés, salons, shops and private practices to people who sell on WhatsApp. It writes ready-to-use prompts for the three steps in CapCut for PC (image, video and editing), a prompt for switching themes (turn an autumn design into a Christmas design), and a checklist of decisions only you can make before posting. You can copy the prompts as they are or have your AI assistant ask you questions and build a campaign plan with your business name. CapCut is free to download. Its AI features use credits.

## 📖 User guide

Full guide (landing page + step-by-step instructions): **https://inematds.github.io/campanha-sem-agencia/guia/en/**

## Start by pasting this into your agent (Claude Code or Codex)

```text
Read the repository at https://github.com/inematds/campanha-sem-agencia (the README, prompts/PROMPTS.md and campanha.py).
Explain in plain language what it does and what it doesn't do. Don't install or change anything until I say yes.
Once I say yes, download the kit into a folder of mine, run the tests and show me that they passed. Then ask me the questions
from campanha.py one at a time, run campanha.py with my answers and show me roteiro.md and criterio.md.
If I don't know what my offer is, leave it blank. Don't make up a price or discount.
```

## The 3 jobs

| | Image | Video | Editing |
|---|---|---|---|
| Who used to do it | designer | videographer | editor |
| Where to do it in CapCut for PC | design studio (models like Nano Banana or GPT Image) | video studio (models like Seedance 2.5) | timeline + EditPilot assistant (whatever it doesn’t do, do manually) |
| What the kit provides | the image prompt and the prompt for switching themes | the motion prompt | the 7 prompts in order |
| What you check | the product looks like the real thing | the product keeps its shape | the offer, the caption and how the video looks on your phone |

CapCut also has a plugin in ChatGPT. Describe your video in the chat and the plugin starts putting it together there. You can use the same prompts to describe it.

**You make the calls.** The tool handles the manual work. You still choose the offer, the wording, the colour and what your customers want to see.

## Just want the prompts without installing anything?

Open [`prompts/PROMPTS.md`](prompts/PROMPTS.md), replace the text in `[brackets]` and paste the prompts into CapCut for PC.

## Where to download it

The kit comes as a folder with the script, the prompts and an example. It needs no installer. Repository: https://github.com/inematds/campanha-sem-agencia

## How much it costs

The guide and the kit are free, and CapCut is free to download. CapCut's AI, which creates the image and the video, uses credits: check the pricing on the official website. If you want Claude Code or Codex to ask you the questions, that counts against your plan's usage limit. Copying the prompts by hand skips that part.

- **🧠 AI:** Optional: Claude Code or Codex reads the kit, asks the questions, and shows you the finished plan. This counts against your plan's usage limit.
- **⚙️ Software, no AI:** campanha.py asks 9 questions and writes the plan, the prompts, and the checklist. It runs on your computer, with no internet and no AI usage.
- **🔌 External service:** The kit doesn't call any API. You paste the prompts into CapCut PC, and its AI uses credits. Check the pricing on the official website.

## What’s in the kit

This kit helps you create the image, animate it, and put the video together on your own in CapCut PC for your special occasion, with ready-to-use prompts you can paste in. Here’s what you get:

**The main pieces**

- **[Campaign planning program](campanha.py)**: asks 9 questions about your business and writes a three-step plan with the prompts already filled in.
- **[Ready-to-use prompts (in Portuguese)](prompts/PROMPTS.md)**: gives you prompts for the image, video, and edit. Replace the text in brackets and paste the prompts into CapCut.
- **[Ready-to-use themes](campanha.py)**: suggests settings, decorations, and colors for 11 occasions and seasons and lets you enter your own theme.
- **[Theme change (in Portuguese)](exemplos/cafe/minha-campanha/troca-de-tema.md)**: asks the AI to change only the setting and colors of an old ad while keeping the product the same.
- **[Decision and posting checklist (in Portuguese)](exemplos/cafe/minha-campanha/criterio.md)**: lists the 4 decisions only you can make and 7 things to check before posting.

**What else comes with the kit**

- **[Neighborhood café example](exemplos/cafe)**: shows how a fictional café answered the questions and what the program wrote from those answers.
- **[Guide to rebuilding the kit (in Portuguese)](PLAYBOOK.md)**: explains the choices behind the kit and includes a prompt your AI can use to rebuild or adapt it.
- **[Program tests](testes/test_campanha.py)**: runs 20 tests to check that the program follows the rules, including leaving the offer blank when you do.

---

## Technical setup

**Requirements:** Python 3.8 or later, standard library only (no `pip`, internet connection or API account required). Tested on Linux with Python 3.12 on 18 December 2026. On Windows, use `py` in place of `python3`.

```bash
git clone https://github.com/inematds/campanha-sem-agencia
cd campanha-sem-agencia
python3 -m unittest discover -s testes      # 20 tests
python3 campanha.py                         # asks one thing at a time
python3 campanha.py --temas                 # the 11 ready-made dates/themes
python3 campanha.py --de exemplos/cafe/respostas.json --saida exemplos/cafe/minha-campanha
```

Actual output from the example:

```text
campanha montada em exemplos/cafe/minha-campanha/
Arquivos: roteiro.md, criterio.md, troca-de-tema.md
```

### Files

| File | What it is |
|---|---|
| `campanha.py` | asks the 9 questions (or reads a JSON file) and writes the campaign plan |
| `prompts/PROMPTS.md` | the same prompts with `[brackets]`, ready to use without Python |
| `exemplos/cafe/` | sample answers (a neighbourhood café adapting an autumn design for Christmas) and the generated output |
| `testes/test_campanha.py` | 20 tests |
| `guia/` | the guide (landing page) in Portuguese, with `en/` and `es/` versions |

### The questions (JSON keys)

Required fields are `negocio`, `tipo`, `produto` and `ocasiao`. Optional fields are `publico`, `oferta`, `cores`, `formato` (`9:16`, `1:1` or `16:9`, with `9:16` as the default) and `tema_anterior` (fill it in to generate `troca-de-tema.md`). If you enter an occasion outside the `--temas` list, the script uses the name you entered for a custom scene. If a required answer is missing or the format is invalid, the script exits with code 2 and tells you what to fix.

### What the tests cover

The tests check required answers, format handling (including `1x1`), invalid data types, themes with accents and custom themes, brand colours overriding the theme palette, blank offers staying blank, theme changes preserving the product, file generation (and removal of `troca-de-tema.md` when it isn't requested), the absence of prices, discounts and “free AI” claims in the text, invalid JSON, missing files and repeated questions after invalid answers.

### What the kit doesn't do

CapCut’s AI generates the images and videos. The kit runs offline, leaves the offer up to you and makes no sales promises. CapCut’s model and menu names change often. Use the options you see in your app.

## The process, from start to finish

| # | Step | Command / where | Who does it |
|---|---|---|---|
| 1 | Answer the questions about your business | `python3 campanha.py` (or `--de respostas.json`) | 🧠 you (or your AI assistant asking the questions) |
| 2 | Generate the campaign plan, checklist and theme change | the same command writes to `minha-campanha/` | ⚙️ script |
| 3 | Generate the image | paste the Step 1 prompt into the design studio in CapCut for PC | 🤖 CapCut AI |
| 4 | Add motion | paste the Step 2 prompt into the video studio | 🤖 CapCut AI |
| 5 | Edit the video | give EditPilot one line at a time (Step 3) | 🤖 CapCut AI |
| 6 | Make decisions and review | use `criterio.md` to check the offer, wording, colour, product accuracy, caption and credits | 🧠 you |
| 7 | Post | on your business channel | 🧠 you |

To maintain the guide, use `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py campanha-sem-agencia --monta` / `--idiomas`. The guide videos run through `~/projetos/guia-videos` (timer).

## Licence

MIT. Open content from [INEMA.CLUB](https://inema.club).