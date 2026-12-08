from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.logger import configurar_logger

logger = configurar_logger()

def iniciar_sesion(navegador):
    navegador.get("https://www.saucedemo.com/")

    login = LoginPage(navegador)
    login.ingresar_usuario("standard_user")
    login.ingresar_password("secret_sauce")
    login.hacer_login()

def test_catalogo_muestra_seis_productos(navegador):
    iniciar_sesion(navegador)

    inventario = InventoryPage(navegador)
    inventario.esperar_catalogo()

    productos = inventario.obtener_productos()

    assert len(productos) == 6
    logger.info("El catálogo muestra seis productos")

def test_obtener_nombre_primer_producto(navegador):
    iniciar_sesion(navegador)

    inventario = InventoryPage(navegador)
    inventario.esperar_catalogo()

    nombre = inventario.obtener_nombre_primer_producto()

    assert nombre == "Sauce Labs Backpack"
    logger.info("Se verificó el nombre del primer producto")

def test_agregar_producto_al_carrito(navegador):
    iniciar_sesion(navegador)

    inventario = InventoryPage(navegador)
    inventario.esperar_catalogo()

    inventario.agregar_primer_producto()
    assert inventario.obtener_contador_carrito() == "1"
    inventario.abrir_carrito()

    carrito = CartPage(navegador)

    carrito.esperar_carrito()

    assert len(carrito.obtener_productos()) == 1
    assert carrito.obtener_nombre_producto() == "Sauce Labs Backpack"

    logger.info("Producto agregado correctamente al carrito")

##---

