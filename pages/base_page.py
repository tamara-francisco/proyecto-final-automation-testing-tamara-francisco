import logging

from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings

logger = logging.getLogger(__name__)

STALE_RETRIES = 3


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.TIMEOUT)

    def _wait_until(self, condition, locator):
        """Espera una condición sobre el locator y registra un error si se agota el tiempo."""
        try:
            return self.wait.until(condition(locator))
        except TimeoutException:
            logger.error(
                "Timeout de %ss esperando '%s' en el elemento %s",
                settings.TIMEOUT, condition.__name__, locator,
            )
            raise

    def _retry_if_stale(self, action, locator):
        """Repite la acción si la página se redibuja y el elemento queda obsoleto (stale)."""
        for attempt in range(1, STALE_RETRIES + 1):
            try:
                return action()
            except StaleElementReferenceException:
                logger.warning(
                    "Elemento obsoleto en %s (intento %s/%s), reintentando",
                    locator, attempt, STALE_RETRIES,
                )
                if attempt == STALE_RETRIES:
                    raise

    def open(self, path=""):
        url = f"{settings.BASE_URL}{path}"
        logger.info("Abriendo URL: %s", url)
        self.driver.get(url)

    def find(self, locator):
        return self._wait_until(EC.visibility_of_element_located, locator)

    def find_all(self, locator):
        return self._wait_until(EC.presence_of_all_elements_located, locator)

    def click(self, locator):
        logger.info("Click en %s", locator)
        self._retry_if_stale(
            lambda: self._wait_until(EC.element_to_be_clickable, locator).click(),
            locator,
        )

    def type_text(self, locator, text, sensitive=False):
        shown = "****" if sensitive else text
        logger.info("Escribiendo '%s' en %s", shown, locator)

        def action():
            element = self.find(locator)
            element.clear()
            element.send_keys(text)

        self._retry_if_stale(action, locator)

    def get_text(self, locator):
        text = self._retry_if_stale(lambda: self.find(locator).text, locator)
        logger.info("Texto leído de %s: '%s'", locator, text)
        return text

    def get_texts(self, locator):
        """Devuelve el texto de todos los elementos que coinciden con el locator."""
        texts = self._retry_if_stale(
            lambda: [element.text for element in self.find_all(locator)], locator
        )
        logger.info("Textos leídos de %s: %s", locator, texts)
        return texts