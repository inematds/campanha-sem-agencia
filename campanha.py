#!/usr/bin/env python3
"""campanha.py — monta o roteiro de uma campanha de pequeno negócio para fazer sozinho no CapCut PC.

O trabalho que pedia três profissionais vira três etapas que você faz no mesmo programa:
  1. a imagem   (o trabalho do designer)   -> estúdio de design
  2. o vídeo    (o trabalho de quem filma) -> estúdio de vídeo
  3. a montagem (o trabalho do editor)     -> linha do tempo + assistente EditPilot

O script NÃO gera imagem nem vídeo e NÃO usa rede: ele escreve os pedidos prontos para colar,
a lista do que só você decide e, se quiser, a "troca de tema" (a peça de outono vira peça de Natal).

Uso:
  python3 campanha.py                                   # pergunta uma coisa por vez
  python3 campanha.py --de exemplos/cafe/respostas.json --saida exemplos/cafe/minha-campanha
  python3 campanha.py --temas                           # lista as datas/temas conhecidos
Só biblioteca padrão do Python 3.8+.
"""
import argparse
import json
import sys
from pathlib import Path

VERSAO = "1.0.0"

# Cada tema: cenário, elementos e paleta. Texto de cena, nunca promessa de venda.
TEMAS = {
    "natal": ("um cenário de Natal", "árvore de Natal desfocada ao fundo, luzinhas, galhos de pinheiro, um pouco de neve artificial", "vermelho, verde-escuro e dourado"),
    "ano-novo": ("uma virada de ano", "taças, brilhos, fitas e confete prateado", "branco, prata e dourado"),
    "verao": ("um dia de verão", "luz forte do sol, sombra de folhas, frutas frescas", "azul, amarelo e branco"),
    "carnaval": ("um bloco de carnaval", "confete, serpentina e glitter colorido", "cores vivas: rosa, verde, amarelo e azul"),
    "pascoa": ("uma manhã de Páscoa", "ovos de chocolate, fitas, flores pequenas", "tons pastel e chocolate"),
    "dia-das-maes": ("um presente para mãe", "flores, laço de fita e um cartão escrito à mão sem texto legível", "rosa, branco e dourado suave"),
    "dia-dos-namorados": ("um presente de namorados", "pétalas, laço vermelho e luz suave", "vermelho, rosa e branco"),
    "dia-dos-pais": ("um presente para pai", "embrulho sóbrio, madeira clara, couro", "azul-marinho, marrom e branco"),
    "dia-das-criancas": ("uma festa de criança", "balões, brinquedos simples e cores alegres", "cores primárias vivas"),
    "outono": ("uma tarde de outono", "folhas secas, luz baixa de fim de tarde, tecidos de lã", "laranja, marrom e creme"),
    "inverno": ("um dia frio de inverno", "manta de lã, caneca quente, vapor", "cinza, azul frio e branco"),
}

FORMATOS = {
    "9:16": "vertical 9:16 (Reels, TikTok, Shorts, status do WhatsApp)",
    "1:1": "quadrado 1:1 (feed do Instagram e do Facebook)",
    "16:9": "horizontal 16:9 (YouTube, tela da loja)",
}

PERGUNTAS = [
    ("negocio", "Nome do negócio", True),
    ("tipo", "Tipo de negócio (ex.: café, salão, loja de roupa, consultório)", True),
    ("produto", "O produto ou serviço que a campanha mostra", True),
    ("ocasiao", "A data ou o tema (ex.: natal, dia-das-maes, verao; --temas mostra a lista)", True),
    ("publico", "Quem você quer atingir (ex.: moradores do bairro, mães que trabalham fora)", False),
    ("oferta", "A sua oferta, com as suas palavras (deixe vazio se ainda não decidiu)", False),
    ("cores", "As cores da sua marca (deixe vazio para usar as do tema)", False),
    ("formato", "Formato: 9:16, 1:1 ou 16:9 [9:16]", False),
    ("tema_anterior", "Já tem uma peça de outra data para reaproveitar? Qual tema (ex.: outono) — vazio se não", False),
]

OBRIGATORIOS = [chave for chave, _, obrig in PERGUNTAS if obrig]


class ErroResposta(ValueError):
    pass


def normaliza_tema(texto):
    """'Dia das Mães' -> 'dia-das-maes'. Retorna a chave conhecida ou o texto limpo (tema livre)."""
    if not texto:
        return ""
    t = texto.strip().lower()
    for a, b in (("ã", "a"), ("á", "a"), ("â", "a"), ("é", "e"), ("ê", "e"), ("í", "i"), ("ó", "o"),
                 ("ô", "o"), ("ú", "u"), ("ç", "c")):
        t = t.replace(a, b)
    t = "-".join(t.replace("_", " ").split())
    return t


def cena_do_tema(tema):
    """(cenário, elementos, paleta). Tema fora da lista vira cena livre com o próprio nome."""
    chave = normaliza_tema(tema)
    if chave in TEMAS:
        return TEMAS[chave]
    nome = tema.strip()
    return (f"o tema '{nome}'", f"elementos que lembrem {nome}, sem exagero", "as cores que combinam com o tema")


def valida(resp):
    """Confere e completa as respostas. Levanta ErroResposta com a lista do que falta."""
    if not isinstance(resp, dict):
        raise ErroResposta("as respostas precisam ser um objeto JSON (chave: valor)")
    limpo = {}
    for chave, _, _ in PERGUNTAS:
        valor = resp.get(chave, "")
        if valor is None:
            valor = ""
        if not isinstance(valor, str):
            raise ErroResposta(f"'{chave}' precisa ser texto")
        limpo[chave] = valor.strip()
    faltam = [c for c in OBRIGATORIOS if not limpo[c]]
    if faltam:
        raise ErroResposta("faltam respostas obrigatórias: " + ", ".join(faltam))
    fmt = limpo["formato"] or "9:16"
    fmt = fmt.replace("x", ":").replace(" ", "")
    if fmt not in FORMATOS:
        raise ErroResposta(f"formato '{limpo['formato']}' não reconhecido; use 9:16, 1:1 ou 16:9")
    limpo["formato"] = fmt
    return limpo


def pedido_imagem(r):
    cenario, elementos, paleta = cena_do_tema(r["ocasiao"])
    cores = r["cores"] or paleta
    return (
        f"Foto publicitária para um negócio do tipo {r['tipo']}. Produto: {r['produto']}. Cena: {cenario}. "
        f"O produto é o herói: grande, nítido, no centro, com luz de estúdio limpa e contraluz suave. "
        f"Ao redor: {elementos}. Paleta: {cores}. Fundo simples que não compete com o produto. "
        f"Formato {FORMATOS[r['formato']]}. Deixe espaço livre em cima para o título. "
        f"Sem texto escrito na imagem, sem logotipo, sem pessoas reconhecíveis."
    )


def pedido_video(r):
    cenario, elementos, _ = cena_do_tema(r["ocasiao"])
    return (
        f"Use a imagem aprovada como primeiro quadro. Movimento de 5 a 8 segundos: a câmera se aproxima devagar "
        f"do produto ({r['produto']}); o cenário ({elementos.split(',')[0]}) se mexe de leve, a luz brilha uma vez no produto. "
        f"Nada novo aparece no quadro e o produto não muda de forma. Clima de {cenario}. "
        f"Formato {r['formato']}."
    )


def pedido_montagem(r):
    oferta = r["oferta"] or "[A SUA OFERTA — escreva você]"
    publico = r["publico"] or "o seu cliente"
    return [
        "Junte o vídeo da etapa 2 com a imagem da etapa 1 no fim (2 segundos parada).",
        f"Coloque o título em cima, em letras grandes: {r['negocio']} — {oferta}.",
        "Tire as pausas e os silêncios, se houver fala.",
        "Coloque legenda automática em português e confira cada palavra.",
        "Melhore a voz (redução de ruído), se houver fala.",
        f"Ponha uma música de fundo calma e baixa, que combine com {publico}.",
        f"Exporte em {r['formato']}, na melhor qualidade.",
    ]


def pedido_retema(r):
    if not r["tema_anterior"]:
        return ""
    _, elementos_novos, paleta_nova = cena_do_tema(r["ocasiao"])
    cen_velho = cena_do_tema(r["tema_anterior"])[0]
    return (
        f"Edite esta imagem: mantenha o produto ({r['produto']}) exatamente igual (forma, cor, rótulo, posição e enquadramento). "
        f"Troque só o cenário de {cen_velho} para {cena_do_tema(r['ocasiao'])[0]}: {elementos_novos}. "
        f"Nova paleta: {r['cores'] or paleta_nova}. Mesma luz no produto. Sem texto escrito, sem pessoas."
    )


CRITERIO = [
    ("A oferta", "o que você oferece, por quanto tempo e para quem. A IA não sabe o que dá lucro no seu caixa."),
    ("A frase", "o título que o seu cliente entende de primeira, com as palavras que ele usa no balcão."),
    ("A cor", "se a peça parece o seu negócio ou parece um anúncio qualquer."),
    ("O que o cliente quer ver", "o produto de verdade, do jeito que ele chega na mão da pessoa."),
]

CONFERIR = [
    "O produto na imagem é o seu produto de verdade (a IA não inventou sabor, tamanho, cor ou embalagem).",
    "Não tem texto torto ou palavra inventada dentro da imagem; o título vai por cima, na montagem.",
    "Preço, data e condição da oferta estão certos e você consegue cumprir.",
    "Nenhum rosto de pessoa real sem autorização; nenhuma marca de outra empresa no quadro.",
    "A legenda automática foi lida palavra por palavra.",
    "Você assistiu o vídeo inteiro no celular, com e sem som, antes de postar.",
    "Você sabe quantos créditos de IA a campanha gastou (o CapCut baixa grátis; a IA dele usa créditos).",
]


def monta_roteiro(r):
    l = []
    l.append(f"# Campanha sem agência — {r['negocio']}\n\n")
    l.append(f"**Produto:** {r['produto']} · **Data/tema:** {r['ocasiao']} · **Formato:** {FORMATOS[r['formato']]}")
    if r["publico"]:
        l.append(f" · **Para:** {r['publico']}")
    l.append("\n\nAntes eram três profissionais. Aqui são três etapas no mesmo programa (CapCut PC). "
             "Faça uma de cada vez e só passe para a próxima quando gostar do resultado.\n")
    l.append("\n## Etapa 1 — A imagem (o trabalho do designer)\n\n")
    l.append("Onde: estúdio de design do CapCut PC (ou qualquer gerador de imagem que você já usa). "
             "Escolha o modelo de imagem que aparecer para você (ex.: Nano Banana ou GPT Image). Cole:\n")
    l.append("\n```text\n" + pedido_imagem(r) + "\n```\n")
    l.append("\nGere 3 ou 4 opções. Fique com a que mostra o produto mais parecido com o real.\n")
    if r["tema_anterior"]:
        l.append(f"\n### Atalho: reaproveitar a peça de {r['tema_anterior']}\n\n")
        l.append("Abra a imagem antiga no editor de imagem e cole o pedido de troca de tema (está em `troca-de-tema.md`). "
                 "Assim você não começa do zero.\n")
    l.append("\n## Etapa 2 — O vídeo (o trabalho de quem filma)\n\n")
    l.append("Onde: estúdio de vídeo do CapCut PC, a partir da imagem da etapa 1 "
             "(o modelo de vídeo que aparecer, ex.: Seedance 2.5). Cole:\n")
    l.append("\n```text\n" + pedido_video(r) + "\n```\n")
    l.append("\nSe o produto mudar de forma no meio do vídeo, gere de novo com movimento menor.\n")
    l.append("\n## Etapa 3 — A montagem (o trabalho do editor)\n\n")
    l.append("Onde: linha do tempo do CapCut PC. Peça ao assistente EditPilot, uma linha por vez "
             "(o que ele não fizer, faça à mão na linha do tempo):\n\n")
    for i, p in enumerate(pedido_montagem(r), 1):
        l.append(f"{i}. {p}\n")
    if not r["oferta"]:
        l.append("\n> A oferta ficou em branco de propósito: ela é decisão sua. Veja `criterio.md`.\n")
    l.append("\n## O que a máquina não faz por você\n\n")
    l.append("A ferramenta faz o braçal. A oferta, a frase, a cor e o que o seu cliente quer ver continuam sendo seus. "
             "Antes de postar, passe pela lista de `criterio.md`.\n")
    return "".join(l)


def monta_criterio(r):
    l = [f"# O critério é seu — {r['negocio']}\n\n",
         "A equipe de três pessoas virou uma pessoa só, com critério. Estas decisões a IA não toma por você:\n\n"]
    for nome, txt in CRITERIO:
        l.append(f"- **{nome}:** {txt}\n")
    l.append("\n## Antes de postar, confira\n\n")
    for c in CONFERIR:
        l.append(f"- [ ] {c}\n")
    return "".join(l)


def monta_retema(r):
    p = pedido_retema(r)
    if not p:
        return ""
    return (f"# Troca de tema — de {r['tema_anterior']} para {r['ocasiao']}\n\n"
            "Abra a peça antiga no editor de imagem do CapCut (ou no gerador que você usa) e cole:\n\n"
            "```text\n" + p + "\n```\n\n"
            "Confira se o produto ficou igual. Se mudou, peça de novo reforçando \"não altere o produto\".\n")


def gera(resp, saida):
    r = valida(resp)
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    feitos = []
    (saida / "roteiro.md").write_text(monta_roteiro(r), encoding="utf-8")
    feitos.append("roteiro.md")
    (saida / "criterio.md").write_text(monta_criterio(r), encoding="utf-8")
    feitos.append("criterio.md")
    retema = monta_retema(r)
    alvo = saida / "troca-de-tema.md"
    if retema:
        alvo.write_text(retema, encoding="utf-8")
        feitos.append("troca-de-tema.md")
    elif alvo.exists():
        alvo.unlink()
    return feitos


def pergunta(entrada=input, saida=print):
    resp = {}
    saida("Campanha sem agência — responda uma pergunta por vez (Enter deixa em branco).")
    for chave, texto, obrig in PERGUNTAS:
        while True:
            valor = entrada(f"{texto}{' *' if obrig else ''}: ").strip()
            if obrig and not valor:
                saida("  Essa é obrigatória.")
                continue
            if chave == "formato" and valor:
                v = valor.replace("x", ":").replace(" ", "")
                if v not in FORMATOS:
                    saida("  Use 9:16, 1:1 ou 16:9.")
                    continue
            resp[chave] = valor
            break
    return resp


def main(argv=None):
    ap = argparse.ArgumentParser(description="Roteiro de campanha para fazer sozinho no CapCut PC.")
    ap.add_argument("--de", help="arquivo JSON com as respostas (mesmas chaves das perguntas)")
    ap.add_argument("--saida", default="minha-campanha", help="pasta de saída [minha-campanha]")
    ap.add_argument("--temas", action="store_true", help="lista as datas/temas conhecidos")
    ap.add_argument("--versao", action="version", version=VERSAO)
    a = ap.parse_args(argv)
    if a.temas:
        for k, (cen, _, pal) in TEMAS.items():
            print(f"{k:18} {cen} · {pal}")
        print("Outro tema também vale: ele vira uma cena livre com o nome que você escrever.")
        return 0
    try:
        if a.de:
            try:
                resp = json.loads(Path(a.de).read_text(encoding="utf-8"))
            except FileNotFoundError:
                raise ErroResposta(f"arquivo não encontrado: {a.de}")
            except json.JSONDecodeError as e:
                raise ErroResposta(f"JSON inválido em {a.de}: {e}")
        else:
            resp = pergunta()
        feitos = gera(resp, a.saida)
    except ErroResposta as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print(f"campanha montada em {a.saida}/")
    print("Arquivos: " + ", ".join(feitos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
