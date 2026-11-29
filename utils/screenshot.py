import re
from datetime import datetime

from config import settings


def save_screenshot(driver, test_name):
    """Guarda una captura como <fecha_hora>_<nombre-del-test>.png y devuelve la ruta."""
    settings.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # Los tests parametrizados llevan [] en el nombre; los reemplazamos para que Windows acepte el archivo
    safe_name = re.sub(r"[^\w\-]", "_", test_name)

    path = settings.SCREENSHOTS_DIR / f"{timestamp}_{safe_name}.png"
    driver.save_screenshot(str(path))
    return path