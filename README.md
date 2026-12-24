# campanha-sem-agencia — a campanha do seu negócio, feita por você no CapCut

[![Campanha sem agência](guia/assets/banner.jpg)](https://inematds.github.io/campanha-sem-agencia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Vídeo (Short): https://youtube.com/shorts/WPxzfdVJNro

A foto do produto, o vídeo e a montagem pediam três profissionais. No CapCut PC as três coisas estão no mesmo programa, e quem faz é você.

## O que é

Você quer a foto, o cartaz e o vídeo da sua data sem esperar três fornecedores. A **Campanha sem agência** é um kit grátis para quem tem um pequeno negócio (café, salão, loja, consultório, quem vende pelo WhatsApp): ele escreve os pedidos prontos para as três etapas no CapCut PC (a imagem, o vídeo e a montagem), a troca de tema (a peça de outono vira peça de Natal) e a lista do que só você decide antes de postar. Dá para usar só copiando os pedidos, ou deixar a sua IA fazer as perguntas e montar o roteiro com o nome do seu negócio. O CapCut baixa grátis; a IA dele usa créditos.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/campanha-sem-agencia/guia/**

## Comece colando isto no seu agente (Claude Code ou Codex)

```text
Leia o repositório https://github.com/inematds/campanha-sem-agencia (o README, o prompts/PROMPTS.md e o campanha.py).
Me explique em linguagem simples o que ele faz e o que ele não faz. Não instale nem mude nada antes do meu sim.
Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois me faça as perguntas
do campanha.py uma por vez, rode o campanha.py com as minhas respostas e me mostre o roteiro.md e o criterio.md.
Se eu não souber a oferta, deixe em branco: não invente preço nem desconto.
```

## Os 3 trabalhos

| | A imagem | O vídeo | A montagem |
|---|---|---|---|
| Quem fazia | designer | quem filma | editor |
| Onde fica no CapCut PC | estúdio de design (modelos como Nano Banana ou GPT Image) | estúdio de vídeo (modelos como Seedance 2.5) | linha do tempo + assistente EditPilot (o que ele não fizer, à mão) |
| O kit entrega | o pedido da imagem e o da troca de tema | o pedido de movimento | os 7 pedidos na ordem |
| Você confere | o produto igual ao real | o produto sem mudar de forma | a oferta, a legenda e o vídeo no celular |

Também existe um plugin do CapCut dentro do ChatGPT: você descreve o vídeo na conversa e ele começa a montar por lá. Os mesmos pedidos servem como descrição.

**O critério é seu.** A ferramenta faz o braçal. A oferta, a frase, a cor e o que o seu cliente quer ver continuam sendo seus.

## Quer só os pedidos, sem instalar?

Abra [`prompts/PROMPTS.md`](prompts/PROMPTS.md), troque o que está entre `[colchetes]` e cole no CapCut PC.

## Onde baixar?

Não há instalador: o kit é uma pasta com o script, os pedidos e um exemplo. Repositório: https://github.com/inematds/campanha-sem-agencia

## Quanto custa

O guia e o kit são gratuitos, e o CapCut baixa grátis. A IA do CapCut, que faz a imagem e o vídeo, usa créditos: confira o preço no site oficial. Se quiser que o Claude Code ou o Codex faça as perguntas, isso gasta o limite do seu plano. Copiar os pedidos à mão dispensa essa parte.

- **🧠 IA:** Opcional: o Claude Code ou o Codex lê o kit, faz as perguntas e mostra o roteiro pronto. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O campanha.py faz 9 perguntas e escreve o roteiro, os pedidos e a lista de conferência. Roda no seu computador, sem internet e sem gastar IA.
- **🔌 Serviço externo:** O kit não chama nenhuma API. Você cola os pedidos no CapCut PC, e a IA dele usa créditos. Confira o preço no site oficial.

## O que vem no kit

Este kit serve para você montar sozinho, no CapCut PC, a imagem, o vídeo e a montagem da campanha da sua data, com pedidos prontos para colar. Para isso, você recebe:

**As peças principais**

- **[Programa que monta o roteiro](campanha.py)**: faz 9 perguntas sobre o seu negócio e escreve o roteiro das três etapas, com os pedidos já preenchidos.
- **[Pedidos prontos para copiar](prompts/PROMPTS.md)**: traz os pedidos de imagem, vídeo e montagem; você troca o que está entre colchetes e cola no CapCut.
- **[Temas prontos](campanha.py)**: sugere cenário, enfeites e cores para 11 datas e estações, e aceita outro tema que você escrever.
- **[Troca de tema](exemplos/cafe/minha-campanha/troca-de-tema.md)**: pede à IA para mudar só o cenário e as cores de uma peça antiga, mantendo o produto igual.
- **[Lista do que só você decide](exemplos/cafe/minha-campanha/criterio.md)**: lembra as 4 decisões que são suas e mostra 7 pontos para conferir antes de postar.

**O que vem junto**

- **[Exemplo de um café de bairro](exemplos/cafe)**: mostra as respostas de um café fictício e os textos que o programa escreveu a partir delas.
- **[Manual para refazer o kit](PLAYBOOK.md)**: explica as decisões do kit e traz o pedido para a sua IA construir ou adaptar um igual.
- **[Testes do programa](testes/test_campanha.py)**: confere em 20 testes se o programa segue as regras, como não inventar a oferta que ficou em branco.

---

## Instalação técnica

**Pré-requisitos:** Python 3.8 ou mais novo, só biblioteca padrão (sem `pip`, sem rede, sem conta de API). Testado em Linux com Python 3.12 em 18/12/2026. No Windows, troque `python3` por `py`.

```bash
git clone https://github.com/inematds/campanha-sem-agencia
cd campanha-sem-agencia
python3 -m unittest discover -s testes      # 20 testes
python3 campanha.py                         # pergunta uma coisa por vez
python3 campanha.py --temas                 # as 11 datas/temas prontos
python3 campanha.py --de exemplos/cafe/respostas.json --saida exemplos/cafe/minha-campanha
```

Saída real do exemplo:

```text
campanha montada em exemplos/cafe/minha-campanha/
Arquivos: roteiro.md, criterio.md, troca-de-tema.md
```

### Arquivos

| Arquivo | O que é |
|---|---|
| `campanha.py` | faz as 9 perguntas (ou lê um JSON) e escreve o roteiro da campanha |
| `prompts/PROMPTS.md` | os mesmos pedidos com `[colchetes]`, para usar sem Python |
| `exemplos/cafe/` | respostas de exemplo (café de bairro, Natal, reaproveitando peça de outono) e a saída gerada |
| `testes/test_campanha.py` | 20 testes |
| `guia/` | o guia (landing) em PT, `en/` e `es/` |

### As perguntas (chaves do JSON)

Obrigatórias: `negocio`, `tipo`, `produto`, `ocasiao`. Opcionais: `publico`, `oferta`, `cores`, `formato` (`9:16`, `1:1` ou `16:9`; padrão `9:16`) e `tema_anterior` (se preenchido, gera `troca-de-tema.md`). Data fora da lista de `--temas` vira uma cena livre com o nome escrito. Resposta faltando ou formato errado: o script para com código 2 e diz o que corrigir.

### O que os testes cobrem

Respostas obrigatórias, formato (aceita `1x1`), tipos errados, tema com acento e tema livre, cores da marca vencendo a paleta, oferta em branco sem inventar, troca de tema mantendo o produto, arquivos gerados (e `troca-de-tema.md` apagado quando não pedido), nenhum preço, desconto ou "IA grátis" nos textos, JSON inválido, arquivo inexistente e a pergunta repetida quando a resposta não serve.

### O que o kit não faz

Não gera imagem nem vídeo (quem gera é a IA do CapCut), não usa rede, não escreve a sua oferta e não promete vendas. Os nomes de modelos e menus do CapCut mudam com frequência: use o que aparecer para você.

## O processo, do início ao fim

| # | Passo | Comando / onde | Quem faz |
|---|---|---|---|
| 1 | Responder as perguntas do negócio | `python3 campanha.py` (ou `--de respostas.json`) | 🧠 você (ou a sua IA perguntando) |
| 2 | Gerar roteiro, critério e troca de tema | o mesmo comando escreve `minha-campanha/` | ⚙️ script |
| 3 | Gerar a imagem | colar o pedido da Etapa 1 no estúdio de design do CapCut PC | 🤖 IA do CapCut |
| 4 | Dar movimento | colar o pedido da Etapa 2 no estúdio de vídeo | 🤖 IA do CapCut |
| 5 | Montar | pedir ao EditPilot, uma linha por vez (Etapa 3) | 🤖 IA do CapCut |
| 6 | Decidir e conferir | `criterio.md`: oferta, frase, cor, produto real, legenda, créditos | 🧠 você |
| 7 | Postar | no canal do seu negócio | 🧠 você |

Manutenção do guia: `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py campanha-sem-agencia --monta` / `--idiomas`; vídeos do guia pelo `~/projetos/guia-videos` (timer).

## Licença

MIT. Conteúdo aberto do [INEMA.CLUB](https://inema.club).
