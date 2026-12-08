import pytest
import base64
from selenium import webdriver
from pathlib import Path
from datetime import datetime
import pytest_html


@pytest.fixture
def navegador():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        yield driver
    finally:
        driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("navegador")

        if driver:
            carpeta = Path("reports/screenshots")
            carpeta.mkdir(parents=True, exist_ok=True)

            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = f"{item.name}_{fecha}.png"
            ruta = carpeta / nombre

            driver.save_screenshot(str(ruta))

            imagen_base64 = base64.b64encode(ruta.read_bytes()).decode("utf-8")

            reporte.extras = getattr(reporte, "extras", [])
            reporte.extras.append(
              pytest_html.extras.image(
                imagen_base64,
                name="Captura del error",
                mime_type="image/png"
              )
            )

