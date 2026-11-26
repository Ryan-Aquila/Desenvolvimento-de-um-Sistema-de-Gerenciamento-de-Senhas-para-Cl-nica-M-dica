import unittest
import tempfile
from pathlib import Path
from datetime import datetime, timedelta
import banco, cadastros, atendimentos
from prioridades import ordenar_fila
from tempo_espera import estimar, media

class TesteClinica(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.original = banco.ARQUIVO
        banco.ARQUIVO = Path(self.tmp.name)/"teste.db"
        banco.iniciar()
        self.eid = banco.consultar("SELECT id FROM especialidades WHERE nome='Clínica Geral'")[0][0]
        self.cid = cadastros.cadastrar_nome("consultorios","Sala 01")
        cadastros.vincular(self.cid,self.eid)
        self.sid = cadastros.cadastrar_especialista("Carlos","carlos","1234",self.cid,self.eid)
    def tearDown(self):
        banco.ARQUIVO = self.original
        self.tmp.cleanup()
    def test_prioridade_fifo_numeracao(self):
        ids = []
        for cat in ("Normal","Gestante","Idoso com 80 anos ou mais","Normal","Idoso com 80 anos ou mais"):
            ids.append(atendimentos.emitir(self.eid,cat))
        self.assertEqual([n for _,n in ids],["N001","P001","P002","N002","P003"])
        fila = ordenar_fila(banco.consultar("SELECT * FROM senhas"))
        self.assertEqual([x["numero"] for x in fila],["P002","P003","P001","N001","N002"])
        self.assertEqual(estimar(self.eid,ids[0][0]),(90,3,"Sala 01"))
        self.assertEqual(atendimentos.chamar(self.sid)["numero"],"P002")
        with self.assertRaises(ValueError):
            atendimentos.chamar(self.sid)
        inicio = (datetime.now()-timedelta(minutes=20)).isoformat()
        banco.executar("UPDATE senhas SET inicio=? WHERE status='Em atendimento'",(inicio,))
        atendimentos.finalizar(self.sid)
        self.assertAlmostEqual(media(self.sid),20,places=1)
        self.assertEqual(atendimentos.chamar(self.sid)["numero"],"P003")
    def test_fila_vazia(self):
        with self.assertRaises(ValueError):
            atendimentos.chamar(self.sid)
        with self.assertRaises(ValueError):
            atendimentos.finalizar(self.sid)
    def test_limite_e_sem_especialista(self):
        for e in banco.consultar("SELECT id FROM especialidades WHERE id!=?",(self.eid,)):
            cadastros.vincular(self.cid,e[0])
            with self.assertRaises(ValueError):
                atendimentos.emitir(e[0],"Normal")
        extra = cadastros.cadastrar_nome("especialidades","Dermatologia")
        with self.assertRaises(ValueError):
            cadastros.vincular(self.cid,extra)
    def test_persistencia(self):
        atendimentos.emitir(self.eid,"Normal")
        banco.iniciar()
        self.assertEqual(len(banco.consultar("SELECT * FROM senhas")),1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
