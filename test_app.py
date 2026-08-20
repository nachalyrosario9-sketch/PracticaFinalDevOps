from app import app

def test_hola_mundo():
    cliente = app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.data.decode() == "Hola Mundo - Practica Final DevOps"