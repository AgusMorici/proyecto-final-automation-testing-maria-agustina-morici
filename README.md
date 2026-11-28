# Proyecto Final - Automation Testing (SauceDemo & ReqRes API)

Framework de automatización de pruebas de **UI** y **API** desarrollado en Python para el Trabajo Final Integrador del curso de QA Automation (Talento Tech). Implementa el patrón **Page Object Model (POM)**, manejo de datos externos, parametrización, logging, generación de reportes HTML con capturas de pantalla ante fallos e integración continua con GitHub Actions.

---

## Tecnologías utilizadas
- **Python 3**
- **Pytest** (`pytest`, `pytest-html`, `pytest-check`, `pytest-rerunfailures`)
- **Selenium WebDriver** (automatización de UI sobre [SauceDemo](https://www.saucedemo.com/))
- **Requests** (automatización de pruebas de API sobre [ReqRes](https://reqres.in/))
- **Git & GitHub** (control de versiones)
- **GitHub Actions** (ejecución automática de pruebas en cada `push` a `main`)

---

## Estructura del proyecto

```text
proyecto-final-automation-testing-maria-agustina-morici/
├── .github/workflows/
│   └── tests.yml          # Workflow de CI/CD en GitHub Actions
├── data/
│   ├── products.json      # Datos de productos para pruebas de carrito
│   └── users.csv          # Credenciales válidas e inválidas para login
├── logs/                  # Archivos de log generados en cada ejecución
├── pages/                 # Page Object Model (POM)
│   ├── cart_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── reports/
│   ├── screenshots/       # Capturas automáticas de pruebas UI fallidas
│   └── report.html        # Reporte HTML generado por pytest-html
├── tests/
│   ├── test_api.py        # Pruebas de API (GET, POST, DELETE y escenarios de error)
│   ├── test_cart.py       # Prueba de agregado y validación en carrito
│   ├── test_inventory.py  # Prueba de catálogo, precios, menú y filtro
│   └── test_login.py      # Prueba parametrizada de login (positivo y negativo)
├── utils/
│   ├── logger.py          # Configuración de logging con timestamp
│   └── reader.py          # Lectura de archivos CSV y JSON
├── conftest.py            # Fixtures (driver, base_url, headers) y hook de screenshots
├── pytest.ini             # Configuración de Pytest y reporte HTML
└── requirements.txt       # Dependencias del proyecto
```

---

## Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/AgusMorici/proyecto-final-automation-testing-maria-agustina-morici.git
   cd proyecto-final-automation-testing-maria-agustina-morici
   ```

2. Instalar todas las dependencias desde `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
   *(En Windows, si `pip` no está en el PATH, ejecutar `py -m pip install -r requirements.txt`).*

---

## Ejecución de las pruebas

Para ejecutar toda la suite de pruebas (UI + API) y generar el reporte automáticamente:
```bash
pytest
```
*(En Windows: `py -m pytest`).*

Para ejecutar un archivo específico:
```bash
pytest tests/test_login.py
pytest tests/test_api.py
```

---

## Casos de prueba cubiertos

### Pruebas de UI (SauceDemo)
- **Login parametrizado (`test_login.py`)**: lectura de `data/users.csv` con escenario positivo (`standard_user`) y escenarios negativos con validación de mensaje de error.
- **Inventario (`test_inventory.py`)**: validación de listado de productos, nombre y precio del primer ítem, visibilidad del menú lateral y del filtro.
- **Carrito (`test_cart.py`)**: lectura de `data/products.json`, agregado del producto al carrito, verificación del contador y validación de nombre y precio dentro del carrito.

### Pruebas de API (ReqRes)
- **GET `/users/2`**: validación de código `200`, header `Content-Type`, estructura/datos JSON y tiempo de respuesta.
- **POST `/users/`**: creación de usuario (`201`) y validación de campos con `pytest-check`.
- **DELETE `/users/2`**: eliminación de usuario (`204`) y cuerpo vacío.
- **GET `/users/23` (negativo)**: usuario inexistente (`404`) y respuesta vacía `{}`.
- **POST `/login` sin password (negativo)**: validación de error `400` y mensaje `"Missing password"`.

---

## Interpretación de los reportes y logs

- **Reporte HTML (`reports/report.html`)**: se genera automáticamente al finalizar `pytest` (configurado en `pytest.ini` con `--self-contained-html`). Muestra el resumen de pruebas ejecutadas, su estado (**Passed** / **Failed** / **Rerun**), la duración de cada test y, en caso de fallo en UI, incluye la captura de pantalla adjunta.
- **Capturas de pantalla (`reports/screenshots/`)**: si una prueba de UI falla, se guarda automáticamente una imagen con el nombre del test y la fecha/hora de ejecución.
- **Logs (`logs/`)**: cada ejecución genera un archivo `log_DDMMYYYY_HHMMSS.log` con el detalle paso a paso y la traza de errores para facilitar la depuración.
- **GitHub Actions**: en cada `push` a la rama `main`, se ejecutan las pruebas automáticamente y el reporte `reports/report.html` queda disponible para descargar como artefacto (`reporte-pytest-html`).