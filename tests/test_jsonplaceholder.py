import logging

import pytest
import requests


logger = logging.getLogger(__name__)
pytestmark = pytest.mark.api
URL_API = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def sesion():
    with requests.Session() as cliente:
        yield cliente


def solicitar(sesion, metodo, ruta, **opciones):
    logger.info("Enviar %s %s", metodo, ruta)
    respuesta = sesion.request(metodo, f"{URL_API}{ruta}", timeout=15, **opciones)
    logger.info("Respuesta para %s %s: HTTP %s", metodo, ruta, respuesta.status_code)
    return respuesta


def test_obtener_publicacion(sesion):
    respuesta = solicitar(sesion, "GET", "/posts/1")

    assert respuesta.status_code == 200
    publicacion = respuesta.json()
    assert isinstance(publicacion, dict)
    assert set(publicacion) == {"id", "userId", "title", "body"}
    assert publicacion["id"] == 1
    assert publicacion["userId"] == 1
    assert isinstance(publicacion["title"], str) and publicacion["title"]
    assert isinstance(publicacion["body"], str) and publicacion["body"]


def test_crear_publicacion(sesion):
    datos = {"userId": 1, "title": "Prueba de API", "body": "Publicación de ejemplo"}
    respuesta = solicitar(sesion, "POST", "/posts", json=datos)

    assert respuesta.status_code == 201
    publicacion = respuesta.json()
    assert isinstance(publicacion, dict)
    assert set(publicacion) == {*datos, "id"}
    assert type(publicacion["id"]) is int and publicacion["id"] > 0
    assert {campo: publicacion[campo] for campo in datos} == datos


def test_eliminar_publicacion(sesion):
    respuesta = solicitar(sesion, "DELETE", "/posts/1")

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


def test_obtener_publicacion_inexistente(sesion):
    respuesta = solicitar(sesion, "GET", "/posts/999999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_obtener_comentarios_de_una_publicacion(sesion):
    respuesta = solicitar(sesion, "GET", "/posts/1")
    assert respuesta.status_code == 200
    id_publicacion = respuesta.json()["id"]
    assert id_publicacion == 1

    respuesta = solicitar(sesion, "GET", f"/posts/{id_publicacion}/comments")
    assert respuesta.status_code == 200
    comentarios = respuesta.json()
    assert isinstance(comentarios, list) and comentarios
    for comentario in comentarios:
        assert set(comentario) == {"postId", "id", "name", "email", "body"}
        assert comentario["postId"] == id_publicacion
