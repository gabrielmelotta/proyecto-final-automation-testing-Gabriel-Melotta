Proyecto Final – Framework de Automatización de Pruebas

Este proyecto implementa un framework de automatización usando:

Python

Pytest

Selenium WebDriver

Requests

Page Object Model (POM)

Reportes HTML

Logging y screenshots

El objetivo es automatizar pruebas de UI y API con una estructura clara y mantenible.

 Estructura del Proyecto
proyecto-final-automation-testing/
│
├── data/                 # Datos externos (CSV)
│   └── users.csv
│
├── logs/                 # Logs generados
│
├── pages/                # Page Object Model
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── reports/              # Reportes y screenshots
│
├── tests/
│   ├── api/              # Pruebas de API
│   │   └── test_reqres_api.py
│   └── ui/               # Pruebas de UI
│       ├── test_login.py
│       └── test_shopping_flow.py
│
├── utils/
│   ├── config.py
│   ├── logger.py
│   └── data_loader.py
│
├── pytest.ini
├── requirements.txt
└── README.md

 Instalación de Dependencias

Ejecutar desde la raíz del proyecto:

pip install -r requirements.txt

 Ejecutar las pruebas

Ejecutar todas las pruebas:

pytest


Si el entorno muestra error de imports, usar:

python -m pytest

 Pruebas UI – Selenium + POM

Incluyen:

 Login exitoso con usuarios del CSV

 Login fallido (escenario negativo)

 Agregar productos al carrito

Flujo de compra completo (checkout)

Logout del usuario

Pruebas API – Requests

Incluyen métodos:

GET

POST

DELETE

Usando la API pública de ReqRes.

Screenshots

Si una prueba falla, se genera una captura automática en:

reports/screenshots/

Reporte HTML

Al ejecutar pytest se genera:

reports/report.html


Este reporte incluye:

Estado de cada test

Duración

Screenshots de fallos

Información adicional

Estado del Proyecto

Este framework cumple con los requisitos del proyecto final:

POM implementado

Pruebas UI + API

Parametrización con CSV

Logging

Screenshots

Reporte HTML

Organización modular

Listo para ser entregado

Nota:
En algunos entornos Windows, pytest puede requerir:

python -m pytest


para resolver correctamente los imports internos.