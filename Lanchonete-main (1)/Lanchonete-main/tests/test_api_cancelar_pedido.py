def test_deve_cancelar_pedido_com_sucesso(client):
    # criar cliente
    client.post("/lanchonete/clientes", json={
        "cpf": "12345678900",
        "nome": "João"
    })

    # criar produto
    client.post("/lanchonete/produtos", json={
        "codigo": 1,
        "valor": 10.0,
        "tipo": 2
    })

    # criar pedido
    client.post("/lanchonete/pedidos", json={
        "cpf": "12345678900",
        "cod_produto": 1,
        "qtd_max_produtos": 5
    })

    # cancelar pedido
    response = client.post("/lanchonete/pedidos/1/cancelar")

    assert response.status_code == 200

    data = response.json()

    assert data["ok"] is True
    assert data["mensagem"] == "Pedido cancelado com sucesso"


def test_nao_deve_cancelar_pedido_inexistente(client):
    response = client.post("/lanchonete/pedidos/999/cancelar")

    assert response.status_code == 400

    data = response.json()

    assert "não pode ser cancelado" in data["detail"]


def test_nao_deve_cancelar_pedido_finalizado(client):
    # criar cliente
    client.post("/lanchonete/clientes", json={
        "cpf": "12345678900",
        "nome": "João"
    })

    # criar produto
    client.post("/lanchonete/produtos", json={
        "codigo": 1,
        "valor": 10.0,
        "tipo": 2
    })

    # criar pedido
    client.post("/lanchonete/pedidos", json={
        "cpf": "12345678900",
        "cod_produto": 1,
        "qtd_max_produtos": 5
    })

    # finalizar pedido
    client.post("/lanchonete/pedidos/1/finalizar")

    # tentar cancelar
    response = client.post("/lanchonete/pedidos/1/cancelar")

    assert response.status_code == 400


def test_deve_listar_pedidos_cancelados(client):
    # criar cliente
    client.post("/lanchonete/clientes", json={
        "cpf": "12345678900",
        "nome": "João"
    })

    # criar produto
    client.post("/lanchonete/produtos", json={
        "codigo": 1,
        "valor": 10.0,
        "tipo": 2
    })

    # criar pedido
    client.post("/lanchonete/pedidos", json={
        "cpf": "12345678900",
        "cod_produto": 1,
        "qtd_max_produtos": 5
    })

    # cancelar pedido
    client.post("/lanchonete/pedidos/1/cancelar")

    response = client.get("/lanchonete/pedidos/cancelados")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["esta_cancelado"] is True