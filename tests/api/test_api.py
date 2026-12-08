import requests
from utils.logger import configurar_logger


logger = configurar_logger()

URL = "https://jsonplaceholder.typicode.com/posts"


def test_obtener_publicacion():
    respuesta = requests.get(f"{URL}/1", timeout=10)

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["id"] == 1
    assert "title" in datos
    assert "body" in datos

    logger.info("GET: publicación obtenida correctamente")


def test_crear_publicacion():
    nueva_publicacion = {
        "title": "Prueba de automatización",
        "body": "Contenido de prueba",
        "userId": 1
    }

    respuesta = requests.post(
        URL,
        json=nueva_publicacion,
        timeout=10
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["title"] == nueva_publicacion["title"]
    assert datos["body"] == nueva_publicacion["body"]
    assert datos["userId"] == 1

    logger.info("POST: publicación creada correctamente")


def test_eliminar_publicacion():
    respuesta = requests.delete(f"{URL}/1", timeout=10)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}

    logger.info("DELETE: publicación eliminada correctamente")

    ##
    
def test_endpoint_inexistente():
    respuesta = requests.get(
        "https://jsonplaceholder.typicode.com/endpoint-inexistente",
        timeout=10
    )

    assert respuesta.status_code == 404

    logger.info("GET: endpoint inexistente devuelve error 404")