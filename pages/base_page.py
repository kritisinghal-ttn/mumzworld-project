"""
Base Page - Common reusable methods for all pages
"""
import logging
from typing import Tuple
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import TimeoutException
logger = logging.getLogger(__name__)


class BasePage:
    """Base Page with common element actions"""

    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=15):
        """Wait until element is visible"""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator, timeout=15):
        """Wait and click element"""
        logger.info(f"Clicking element: {locator}")
        element = self.wait_for_element(locator, timeout)
        element.click()

    def clear_and_send_keys(self, locator, text, timeout=15):
        """Clear field and send keys"""
        logger.info(f"Typing '{text}' into element: {locator}")
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=15):
        """Get element text"""
        element = self.wait_for_element(locator, timeout)
        return element.text

    def is_element_visible(self, locator, timeout=10):
        """Return True if element appears"""
        try:
            self.wait_for_element(locator, timeout)
            return True
        except:
            return False

    def find_elements(self, locator: Tuple[str, str], timeout: int = 20):
        """
        Find multiple elements with explicit wait
        
        Args:
            locator: Tuple of (By strategy, locator value)
            timeout: Wait timeout in seconds
            
        Returns:
            List of WebElements
        """
        try:
            self.logger.debug(f"Finding elements: {locator}")
            elements = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
            return elements
        except TimeoutException:
            self.logger.error(f"Elements not found: {locator}")
            raise

        # -------------------------
    #    TAP METHOD ADDED 
    # -------------------------
    def tap(self, locator, timeout=15):
        """Tap a mobile element (same as click but more reliable for Appium)"""
        logger.info(f"Tapping element: {locator}")
        element = self.wait_for_element(locator, timeout)
        element.click()