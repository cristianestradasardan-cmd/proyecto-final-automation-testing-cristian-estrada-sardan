from selenium.webdriver.common.by import By


class LoginPage:

    def __init__(self, navegador):
        self.navegador = navegador

    def ingresar_usuario(self, usuario):
        self.navegador.find_element(By.ID, "user-name").send_keys(usuario)

    def ingresar_password(self, password):
        self.navegador.find_element(By.ID, "password").send_keys(password)

    def hacer_login(self):
        self.navegador.find_element(By.ID, "login-button").click()

    def obtener_mensaje_error(self):
        return self.navegador.find_element(
            By.CSS_SELECTOR, "[data-test='error']"
        ).text
