# PLAYBOOK — Campanha sem agência, da pasta vazia ao kit funcionando

Para quem quer reconstruir (ou adaptar para outro programa de edição) o kit deste repositório.

## 1. Árvore final

```text
campanha-sem-agencia/
├── campanha.py               # perguntas → roteiro.md, criterio.md, troca-de-tema.md
├── prompts/PROMPTS.md        # os mesmos pedidos com [colchetes], sem Python
├── exemplos/cafe/            # respostas.json + minha-campanha/ (saída gerada)
├── testes/test_campanha.py   # unittest, sem dependências
└── guia/                     # landing PT + en/ + es/
```

## 2. Decisões que sustentam o kit

1. **Três etapas, uma de cada vez** (imagem → vídeo → montagem): a pessoa só gasta crédito de vídeo depois de aprovar a imagem.
2. **O pedido da imagem proíbe texto dentro da imagem**: o título entra na montagem, onde dá para corrigir.
3. **O pedido do vídeo pede movimento pequeno** e "nada novo no quadro": movimento grande é o que mais deforma o produto.
4. **A oferta nunca é inventada**: em branco, vira `[A SUA OFERTA — escreva você]`.
5. **Troca de tema** = editar a peça antiga mantendo o produto, trocando só cenário e paleta.
6. **Sem rede e sem dependências**: o kit escreve texto; quem gera é a IA do editor.

## 3. Construir

Prompt para o Claude Code ou o Codex, numa pasta vazia:

```text
Crie campanha.py (Python 3.8+, só biblioteca padrão) que pergunta: negocio, tipo, produto, ocasiao (obrigatórias),
publico, oferta, cores, formato (9:16|1:1|16:9, padrão 9:16) e tema_anterior (opcionais), ou lê essas chaves de um JSON
(--de). Tenha um dicionário de temas (natal, ano-novo, verao, carnaval, pascoa, dia-das-maes, dia-dos-namorados,
dia-dos-pais, dia-das-criancas, outono, inverno) com cenário, elementos e paleta; tema desconhecido vira cena livre.
Escreva em --saida: roteiro.md (Etapa 1 imagem com pedido sem texto na imagem; Etapa 2 vídeo de 5 a 8 s com movimento
pequeno; Etapa 3 montagem com 7 pedidos para o assistente da linha do tempo), criterio.md (oferta, frase, cor, o que o
cliente quer ver + lista de conferência) e troca-de-tema.md só se tema_anterior vier. Nunca invente oferta, preço ou
desconto. Erro de entrada = mensagem clara e código 2. Escreva testes unittest para cada regra.
```

## 4. Testar

```bash
python3 -m unittest discover -s testes -v
python3 campanha.py --de exemplos/cafe/respostas.json --saida /tmp/teste-campanha
```

Pronto quando: os 20 testes passam e `/tmp/teste-campanha` tem `roteiro.md`, `criterio.md` e `troca-de-tema.md`.

## 5. Fluxo

```text
você (9 respostas) ──► campanha.py ──► roteiro.md ──► CapCut PC: design → vídeo → linha do tempo/EditPilot
                                    └► criterio.md ──► você decide e confere ──► posta
```
