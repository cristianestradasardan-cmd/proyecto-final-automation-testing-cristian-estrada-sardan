from selenium.webdriver.common.by import By


class CartPage:

    def __init__(self, navegador):
        self.navegador = navegador

    def obtener_productos(self):
        return self.navegador.find_elements(
            By.CLASS_NAME, "cart_item"
        )

    def obtener_nombre_producto(self):
        return self.navegador.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

    def continuar_compra(self):
        self.navegador.find_element(
            By.ID, "continue-shopping"
        ).click()

    def iniciar_checkout(self):
        self.navegador.find_element(
            By.ID, "checkout"
        ).click()

