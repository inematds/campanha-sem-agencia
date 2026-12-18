import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import campanha as c  # noqa: E402

BASE = {"negocio": "Salão Bela", "tipo": "salão", "produto": "escova modelada", "ocasiao": "natal"}


class TestValida(unittest.TestCase):
    def test_obrigatorios(self):
        with self.assertRaises(c.ErroResposta) as e:
            c.valida({"negocio": "X"})
        self.assertIn("produto", str(e.exception))

    def test_formato_padrao_e_x(self):
        self.assertEqual(c.valida(dict(BASE))["formato"], "9:16")
        self.assertEqual(c.valida(dict(BASE, formato="1x1"))["formato"], "1:1")

    def test_formato_invalido(self):
        with self.assertRaises(c.ErroResposta):
            c.valida(dict(BASE, formato="4:3"))

    def test_tipo_errado(self):
        with self.assertRaises(c.ErroResposta):
            c.valida(dict(BASE, oferta=10))
        with self.assertRaises(c.ErroResposta):
            c.valida(["lista"])

    def test_none_vira_vazio(self):
        self.assertEqual(c.valida(dict(BASE, oferta=None))["oferta"], "")


class TestTemas(unittest.TestCase):
    def test_normaliza(self):
        self.assertEqual(c.normaliza_tema("Dia das Mães"), "dia-das-maes")
        self.assertEqual(c.normaliza_tema("  Páscoa "), "pascoa")

    def test_tema_livre(self):
        cen, el, pal = c.cena_do_tema("Festa Junina")
        self.assertIn("Festa Junina", cen)

    def test_tema_conhecido(self):
        self.assertIn("Natal", c.cena_do_tema("NATAL")[0])


class TestPedidos(unittest.TestCase):
    def test_imagem_sem_texto_e_formato(self):
        r = c.valida(dict(BASE))
        p = c.pedido_imagem(r)
        self.assertIn("escova modelada", p)
        self.assertIn("Sem texto escrito", p)
        self.assertIn("9:16", p)

    def test_cores_da_marca_vencem(self):
        r = c.valida(dict(BASE, cores="lilás e preto"))
        self.assertIn("lilás e preto", c.pedido_imagem(r))

    def test_oferta_em_branco_nao_inventa(self):
        r = c.valida(dict(BASE))
        texto = " ".join(c.pedido_montagem(r))
        self.assertIn("[A SUA OFERTA", texto)
        self.assertNotIn("%", texto)

    def test_oferta_da_pessoa(self):
        r = c.valida(dict(BASE, oferta="escova + hidratação na semana do Natal"))
        self.assertIn("escova + hidratação", " ".join(c.pedido_montagem(r)))

    def test_retema(self):
        r = c.valida(dict(BASE, tema_anterior="outono"))
        p = c.pedido_retema(r)
        self.assertIn("exatamente igual", p)
        self.assertIn("outono", p)
        self.assertEqual(c.pedido_retema(c.valida(dict(BASE))), "")


class TestGera(unittest.TestCase):
    def test_arquivos(self):
        with tempfile.TemporaryDirectory() as d:
            feitos = c.gera(dict(BASE, tema_anterior="outono"), d)
            self.assertEqual(feitos, ["roteiro.md", "criterio.md", "troca-de-tema.md"])
            rot = (Path(d) / "roteiro.md").read_text(encoding="utf-8")
            for etapa in ("Etapa 1", "Etapa 2", "Etapa 3", "EditPilot", "braçal"):
                self.assertIn(etapa, rot)
            crit = (Path(d) / "criterio.md").read_text(encoding="utf-8")
            self.assertIn("créditos", crit)

    def test_sem_retema_remove_antigo(self):
        with tempfile.TemporaryDirectory() as d:
            c.gera(dict(BASE, tema_anterior="outono"), d)
            feitos = c.gera(dict(BASE), d)
            self.assertNotIn("troca-de-tema.md", feitos)
            self.assertFalse((Path(d) / "troca-de-tema.md").exists())

    def test_nada_de_preco_ou_gratis_na_ia(self):
        with tempfile.TemporaryDirectory() as d:
            c.gera(dict(BASE), d)
            tudo = "".join(p.read_text(encoding="utf-8") for p in Path(d).iterdir()).lower()
            self.assertNotIn("r$", tudo)
            self.assertNotIn("ia grátis", tudo)
            self.assertNotIn("desconto", tudo)


class TestCli(unittest.TestCase):
    def test_exemplo(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(c.main(["--de", str(RAIZ / "exemplos/cafe/respostas.json"), "--saida", d]), 0)
            self.assertTrue((Path(d) / "troca-de-tema.md").exists())

    def test_json_ruim(self):
        with tempfile.TemporaryDirectory() as d:
            ruim = Path(d) / "r.json"
            ruim.write_text("{nao é json", encoding="utf-8")
            self.assertEqual(c.main(["--de", str(ruim), "--saida", d]), 2)
            self.assertEqual(c.main(["--de", str(Path(d) / "nao-existe.json"), "--saida", d]), 2)

    def test_temas(self):
        self.assertEqual(c.main(["--temas"]), 0)

    def test_pergunta_repete(self):
        respostas = iter(["", "Café", "café", "bolo", "natal", "", "", "", "4:3", "1:1", ""])
        msgs = []
        r = c.pergunta(entrada=lambda _: next(respostas), saida=msgs.append)
        self.assertEqual(r["negocio"], "Café")
        self.assertEqual(r["formato"], "1:1")
        self.assertTrue(any("obrigatória" in m for m in msgs))


if __name__ == "__main__":
    unittest.main()
