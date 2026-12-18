# Pedidos prontos — campanha sem agência (sem precisar de Python)

Troque o que está entre `[colchetes]` e cole no CapCut PC (ou em qualquer gerador que você já usa).
Faça uma etapa por vez. Só passe para a próxima quando gostar do resultado.

## Etapa 1 — A imagem (o trabalho do designer)

Onde: estúdio de design do CapCut PC. Escolha o modelo de imagem que aparecer para você (ex.: Nano Banana ou GPT Image).

```text
Foto publicitária para um negócio do tipo [café / salão / loja]. Produto: [o seu produto, do jeito que ele é].
Cena: [a data: Natal, Dia das Mães, verão…]. O produto é o herói: grande, nítido, no centro, com luz de estúdio
limpa e contraluz suave. Ao redor: [2 ou 3 elementos da data]. Paleta: [as cores da sua marca].
Fundo simples que não compete com o produto. Formato vertical 9:16. Deixe espaço livre em cima para o título.
Sem texto escrito na imagem, sem logotipo, sem pessoas reconhecíveis.
```

Gere 3 ou 4 opções. Fique com a que mostra o produto mais parecido com o real.

## Atalho — reaproveitar uma peça antiga (troca de tema)

```text
Edite esta imagem: mantenha o produto ([o seu produto]) exatamente igual (forma, cor, rótulo, posição e
enquadramento). Troque só o cenário de [tema antigo] para [tema novo]: [elementos da data nova].
Nova paleta: [cores]. Mesma luz no produto. Sem texto escrito, sem pessoas.
```

## Etapa 2 — O vídeo (o trabalho de quem filma)

Onde: estúdio de vídeo do CapCut PC, a partir da imagem aprovada (o modelo de vídeo que aparecer, ex.: Seedance 2.5).

```text
Use a imagem aprovada como primeiro quadro. Movimento de 5 a 8 segundos: a câmera se aproxima devagar do
produto ([o seu produto]); o cenário se mexe de leve, a luz brilha uma vez no produto. Nada novo aparece no
quadro e o produto não muda de forma. Formato 9:16.
```

## Etapa 3 — A montagem (o trabalho do editor)

Onde: linha do tempo do CapCut PC. Peça ao assistente EditPilot, uma linha por vez
(o que ele não fizer, faça à mão na linha do tempo):

1. Junte o vídeo com a imagem no fim (2 segundos parada).
2. Coloque o título em cima, em letras grandes: [nome do negócio] — [a sua oferta].
3. Tire as pausas e os silêncios, se houver fala.
4. Coloque legenda automática em português e confira cada palavra.
5. Melhore a voz (redução de ruído), se houver fala.
6. Ponha uma música de fundo calma e baixa.
7. Exporte em 9:16, na melhor qualidade.

## Pelo ChatGPT

O CapCut também tem um plugin dentro do ChatGPT: você descreve o vídeo na conversa e ele começa a montar por lá.
Os mesmos pedidos acima servem como descrição.

## O que só você decide

A oferta, a frase, a cor e o que o seu cliente quer ver. Lista completa e conferência antes de postar:
gere com `python3 campanha.py` (arquivo `criterio.md`) ou veja o exemplo em
[`exemplos/cafe/minha-campanha/criterio.md`](../exemplos/cafe/minha-campanha/criterio.md).
