import json
import pytest
from pathlib import Path

from pages.login_page import LoginPage
from utils.logger import configurar_logger


ruta_datos = Path(__file__).resolve().parents[2] / "data" / "usuarios.json"

with open(ruta_datos, encoding="utf-8") as archivo:
    usuarios = json.load(archivo)

logger = configurar_logger()


@pytest.mark.parametrize("datos", usuarios)
def test_login(navegador, datos):
    navegador.get("https://www.saucedemo.com/")

    login = LoginPage(navegador)

    login.ingresar_usuario(datos["usuario"])
    login.ingresar_password(datos["password"])
    login.hacer_login()

    if datos["resultado"] == "exitoso":
        assert "inventory.html" in navegador.current_url
        logger.info("Login exitoso con usuario: %s", datos["usuario"])

    else:
        mensaje = login.obtener_mensaje_error()
        assert "Username and password do not match" in mensaje
        logger.info("Login negativo validado correctamente")

