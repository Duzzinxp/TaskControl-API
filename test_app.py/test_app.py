from app import app

def test_rota_principal():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas")

    assert resposta.status_code == 200



def test_cadastrar_tarefa():
    cliente = app.test_client()

    resposta = cliente.post("/tarefas", json={
        "titulo": "Estudar Python",
        "descricao": "Aprender testes com Pytest"
    })

    assert resposta.status_code == 201



def test_cadastrar_tarefa_sem_titulo():
    cliente = app.test_client()

    resposta = cliente.post("/tarefas", json={
        "descricao": "Tarefa sem título"
    })

    assert resposta.status_code == 400

def test_tarefa_nao_encontrada():
    cliente = app.test_client()

    resposta = cliente.get("/tarefas/9999")

    assert resposta.status_code == 404