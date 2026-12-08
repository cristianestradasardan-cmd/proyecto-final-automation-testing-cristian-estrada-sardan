
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    def __init__(self, navegador):
        self.navegador = navegador
        self.espera = WebDriverWait(navegador, 10)

    def esperar_catalogo(self):
        self.espera.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_list")
            )
        )

    def obtener_productos(self):
        return self.navegador.find_elements(
            By.CLASS_NAME, "inventory_item"
        )

    def obtener_nombre_primer_producto(self):
        return self.navegador.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

    def agregar_primer_producto(self):
        localizador = (By.CSS_SELECTOR, ".inventory_item button")

        boton = self.espera.until(
            EC.element_to_be_clickable(localizador)
        )

        boton.click()

        self.espera.until(
            EC.text_to_be_present_in_element(localizador, "Remove")
        )

    def abrir_carrito(self):
        enlace = self.espera.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        )
        enlace.click()

    def obtener_contador_carrito(self):
        elementos = self.navegador.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )

        if elementos:
            return elementos[0].text

        return "0"