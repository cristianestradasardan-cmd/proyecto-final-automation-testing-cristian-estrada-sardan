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
        self.navegador.find_element(
            By.CSS_SELECTOR, ".inventory_item button"
        ).click()

    def abrir_carrito(self):
        self.navegador.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()