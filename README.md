# Proyecto Final – Automation Testing

[![Pruebas automatizadas](https://github.com/tamara-francisco/proyecto-final-automation-testing-tamara-francisco/actions/workflows/tests.yml/badge.svg)](https://github.com/tamara-francisco/proyecto-final-automation-testing-tamara-francisco/actions/workflows/tests.yml)

Framework de automatización de pruebas desarrollado como **Trabajo Final Integrador** del curso de QA Automation. Cubre pruebas de **UI** sobre [SauceDemo](https://www.saucedemo.com) y pruebas de **API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com).

## Propósito

Demostrar un framework de testing completo, mantenible y fácil de ampliar, que combina:

- Pruebas de interfaz con Selenium WebDriver y el patrón Page Object Model.
- Pruebas de API con la biblioteca Requests.
- Datos de prueba externos (JSON y CSV) para ejecutar los mismos tests con distintos conjuntos de datos.
- Capturas de pantalla automáticas cuando un test falla.
- Reportes HTML y logs detallados.
- Ejecución automática en cada push con GitHub Actions.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje del framework |
| Selenium WebDriver 4 | Automatización de la UI |
| Requests | Automatización de la API |
| pytest | Ejecución de tests, fixtures y parametrización |
| pytest-html | Reporte HTML |
| logging (módulo estándar) | Registro de la ejecución |
| GitHub Actions | Integración continua |
| Git y GitHub | Control de versiones |

## Casos de prueba

**UI – SauceDemo (12 ejecuciones)**

| Test | Tipo | Datos |
|---|---|---|
| `test_login_exitoso` | Positivo | `data/login_data.json` (2 usuarios) |
| `test_login_invalido` | Negativo | `data/login_data.json` (4 casos: usuario inexistente, usuario bloqueado, usuario vacío, contraseña vacía) |
| `test_agregar_producto_al_carrito` | Flujo | – |
| `test_checkout_completo` | Flujo de punta a punta | `data/checkout_data.csv` (3 compradores) |
| `test_ordenar_productos_por_precio_ascendente` | Navegación | – |
| `test_logout` | Navegación | – |

**API – JSONPlaceholder (6 tests)**

| Test | Método | Escenario |
|---|---|---|
| `test_get_post_existente` | GET | Éxito: status, tipo de contenido, estructura y contenido del JSON |
| `test_get_posts_filtrados_por_usuario` | GET con parámetros | Éxito: filtrado por `userId` |
| `test_get_post_inexistente_devuelve_404` | GET | Error: recurso inexistente |
| `test_crear_post` | POST | Éxito: creación y datos devueltos |
| `test_eliminar_post` | DELETE | Éxito |
| `test_flujo_encadenado` | GET → GET → POST | Cada petición usa un dato de la anterior |

## Estructura del proyecto

```
proyecto-final-automation-testing-tamara-francisco/
├── .github/workflows/
│   └── tests.yml              # Pipeline de CI (GitHub Actions)
├── config/
│   └── settings.py            # URL base, timeouts, credenciales públicas y rutas
├── data/
│   ├── login_data.json        # Datos de login (válidos e inválidos)
│   └── checkout_data.csv      # Datos de compradores para el checkout
├── pages/                     # Page Objects
│   ├── base_page.py           # Acciones comunes: esperas, click, escritura, reintentos
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py            # Fixtures, screenshots al fallar y logs por test
│   ├── ui/                    # Tests de interfaz
│   │   ├── test_login.py
│   │   ├── test_inventario.py
│   │   └── test_compra.py
│   └── api/                   # Tests de API
│       ├── conftest.py
│       └── test_posts_api.py
├── utils/
│   ├── api_client.py          # Cliente HTTP reutilizable
│   ├── data_reader.py         # Lectura de archivos JSON y CSV
│   └── screenshot.py          # Captura de pantalla con fecha y nombre del test
├── reports/                   # Se genera al ejecutar (no se versiona)
├── pytest.ini
├── requirements.txt
└── README.md
```

## Decisiones de diseño

- **Page Object Model:** cada página tiene su clase con locators y acciones. Los tests solo describen qué se verifica; si cambia un locator, se corrige en un único lugar.
- **Esperas explícitas:** `BasePage` espera a que los elementos estén listos (nunca usa `sleep`) y reintenta ante `StaleElementReferenceException`.
- **Tests independientes:** cada test crea y cierra su propio navegador (fixture de alcance *function*), por lo que la falla de uno no afecta a los demás.
- **Datos separados del código:** los datos de prueba viven en `data/` y se leen con `utils/data_reader.py`.
- **Fácil de ampliar:** para sumar una prueba basta con crear una página en `pages/` (si hace falta), un test en `tests/` y, si corresponde, un archivo de datos en `data/`.

## Instalación

**Requisitos previos:** Python 3.10 o superior, Google Chrome y Git. No hace falta descargar ChromeDriver: Selenium lo gestiona automáticamente (la primera ejecución puede tardar más por esa descarga).

```bash
# 1. Clonar el repositorio
git clone https://github.com/tamara-francisco/proyecto-final-automation-testing-tamara-francisco.git
cd proyecto-final-automation-testing-tamara-francisco

# 2. Crear el entorno virtual
python -m venv venv

# 3. Activarlo (según tu terminal)
source venv/Scripts/activate     # Windows - Git Bash
venv\Scripts\activate            # Windows - PowerShell / CMD
source venv/bin/activate         # Mac / Linux

# 4. Instalar las dependencias
pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

| Comando | Qué hace |
|---|---|
| `pytest` | Ejecuta toda la suite (UI y API) |
| `pytest -m ui` | Solo las pruebas de UI |
| `pytest -m api` | Solo las pruebas de API |
| `pytest tests/ui/test_login.py` | Un archivo en particular |
| `pytest -k checkout` | Los tests cuyo nombre contiene "checkout" |
| `pytest -o log_cli=true -o log_cli_level=INFO` | Muestra el log en vivo en la consola |

Para ejecutar sin abrir el navegador (modo headless):

```bash
HEADLESS=true pytest                    # Git Bash / Mac / Linux
$env:HEADLESS="true"; pytest            # PowerShell
set HEADLESS=true && pytest             # CMD
```

## Cómo interpretar los reportes

Cada ejecución genera la carpeta `reports/` (se sobrescribe en cada corrida):

| Archivo | Contenido |
|---|---|
| `reports/report.html` | Reporte HTML con el resultado de cada test |
| `reports/screenshots/` | Capturas de los tests fallidos |
| `reports/logs/test_run.log` | Log detallado de la ejecución |

### Reporte HTML (`reports/report.html`)

![Ejemplo del reporte HTML](docs/img/reporte.png)

Abrilo con doble clic en cualquier navegador. Es un único archivo con todo incrustado.

| Elemento | Qué muestra |
|---|---|
| Resumen superior | Cantidad de tests ejecutados, pasados, fallados o con error, y el tiempo total |
| Filtros Passed / Failed | Permiten ver solo los tests de cada estado |
| Columnas Result, Test y Duration | Estado, nombre del test (con el identificador del caso entre corchetes, por ejemplo `test_login_invalido[usuario_bloqueado]`) y duración |
| Clic sobre un test fallido | Despliega la traza del error y la **captura de pantalla** del momento del fallo |

### Capturas de pantalla

Se guardan automáticamente cuando un test de UI falla, con el formato `AAAAMMDD_HHMMSS_nombre-del-test.png`. Por ejemplo: `20261202_143015_test_login_invalido_usuario_bloqueado.png`.

### Log de ejecución

Cada línea tiene el formato `fecha hora | nivel | módulo | mensaje`:

```
2026-12-02 14:30:13 | INFO     | pages.base_page | Click en ('id', 'login-button')
```

- `INFO`: paso normal (apertura de URL, clicks, texto escrito, peticiones HTTP).
- `WARNING`: un reintento ante un elemento obsoleto.
- `ERROR`: timeouts y tests fallidos, con la ruta de su captura.

Las contraseñas no se escriben en el log.

## Integración continua

El workflow `.github/workflows/tests.yml` ejecuta toda la suite en modo headless en cada `push` (y también a mano, desde la pestaña **Actions**). Al terminar guarda la carpeta `reports/` como artefacto:

1. Entrá a la pestaña **Actions** del repositorio y abrí la ejecución que quieras revisar.
2. Bajá hasta la sección **Artifacts** y descargá `reportes-pruebas`.
3. Descomprimí el `.zip` y abrí `report.html`.

## Flujo de trabajo con Git

El proyecto se desarrolló por fases: una rama por funcionalidad (`feature/...`), integrada a `main` mediante Pull Request.

## Autora

**Tamara Francisco**