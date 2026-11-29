import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings

logger = logging.getLogger(__name__)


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
        self._wait_until(EC.element_to_be_clickable, locator).click()

    def type_text(self, locator, text, sensitive=False):
        shown = "****" if sensitive else text
        logger.info("Escribiendo '%s' en %s", shown, locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        text = self.find(locator).text
        logger.info("Texto leído de %s: '%s'", locator, text)
        return text