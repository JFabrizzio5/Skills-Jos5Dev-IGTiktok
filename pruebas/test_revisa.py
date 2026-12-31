import importlib.util
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "skills"


def carga(skill):
    ruta = RAIZ / skill / "scripts" / "revisa.py"
    spec = importlib.util.spec_from_file_location(skill.replace("-", "_"), ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


class Docker(unittest.TestCase):
    m = carga("docker-sin-sorpresas")

    def test_detecta_problemas(self):
        avisos = " ".join(self.m.dockerfile("FROM node:latest\nENV API_KEY=abc\nCOPY . .\nRUN npm ci\n"))
        for parte in ("versión fija", "USER", "secreto", "antes de instalar"):
            self.assertIn(parte, avisos)

    def test_no_se_queja_de_uno_correcto(self):
        bien = "FROM node:22-alpine AS base\nCOPY package*.json ./\nRUN npm ci\nCOPY . .\nFROM base\nUSER node\n"
        self.assertEqual(self.m.dockerfile(bien), [])

    def test_registro_con_puerto(self):
        self.assertIn("versión fija", " ".join(self.m.dockerfile("FROM localhost:5000/app\nUSER app\n")))

    def test_puerto_de_base_abierto(self):
        self.assertEqual(len(self.m.compose('ports:\n  - "6379:6379"\n')), 1)
        self.assertEqual(self.m.compose('ports:\n  - "127.0.0.1:6379:6379"\n'), [])


class Pagina(unittest.TestCase):
    m = carga("pagina-sin-cara-de-ia")

    def test_detecta_señales(self):
        nombres = {n for _, n in self.m.revisa('<title>Vite App</title>\n<a href="#">✨ Impulsado por IA</a>')}
        self.assertEqual(len(nombres), 4)

    def test_texto_normal(self):
        self.assertEqual(self.m.revisa('<h1>Cortes a domicilio</h1>\n<a href="/precios">Ver precios</a>'), [])


if __name__ == "__main__":
    unittest.main()
