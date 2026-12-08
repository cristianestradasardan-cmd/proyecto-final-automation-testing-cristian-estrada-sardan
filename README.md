# Proyecto Final de Automation Testing

Proyecto de automatización de pruebas utilizando Python, Pytest, Selenium y Requests.

## Objetivo

Realizar pruebas automatizadas sobre una aplicación web y una API.

## Herramientas utilizadas

- Python
- Pytest
- Selenium
- Requests
- Pytest HTML
- Git y GitHub

## Estructura del proyecto

- pages: contiene las páginas de la aplicación.
- tests: contiene las pruebas de UI y API.
- data: contiene los datos de prueba.
- utils: contiene funciones auxiliares.
- reports: almacena reportes y capturas.
- conftest.py: configura el navegador y las capturas.
- pytest.ini: configura Pytest.

## Pruebas de interfaz

Se utiliza SauceDemo para verificar:

- Inicio de sesión correcto.
- Inicio de sesión incorrecto.
- Visualización de productos.
- Nombre de productos.
- Agregar productos al carrito.

## Pruebas de API

Se utiliza JSONPlaceholder para realizar pruebas con:

- GET
- POST
- DELETE

Se verifican los códigos de respuesta y el contenido JSON.

## Instalación

Instalar las dependencias con:

    python -m pip install -r requirements.txt

## Ejecución

Para ejecutar todas las pruebas:

    python -m pytest

## Reportes

El reporte HTML se genera en:

    reports/reporte.html

Las capturas de pantalla se generan automáticamente cuando falla una prueba de interfaz.

## Registro de pruebas

Las pruebas generan un reporte HTML con el resultado de cada ejecución.

- PASSED: la prueba se ejecutó correctamente.
- FAILED: la prueba presentó un error.
- Las capturas de pantalla se adjuntan al reporte cuando falla una prueba de interfaz.
