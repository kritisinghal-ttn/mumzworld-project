from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
import logging
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from typing import Tuple

logger = logging.getLogger(__name__)

class ProductPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.logger = logger   # Logger instance for this page
    
    # Locators representing elements on the product and search screens
    explore_tab = (By.XPATH, '//android.widget.Button[@content-desc="Explore"]')
    HOME_SEARCH_BAR = (AppiumBy.XPATH, "//android.widget.EditText[@text='Search Mumzworld']")
    suggestion_items = (By.XPATH, "//android.widget.TextView")
    add_icon_btn = (By.XPATH, "(//com.horcrux.svg.SvgView[@resource-id='phosphor-react-native-plus-bold'])[1]/com.horcrux.svg.GroupView/com.horcrux.svg.PathView")

    
    def open_explore(self):
        """Opens the Explore tab by waiting for it and tapping it."""
        self.wait_for_element(self.explore_tab)
        self.tap(self.explore_tab)

    def open_search(self):
        """Opens the search bar by waiting for it and tapping it."""
        self.wait_for_element(self.HOME_SEARCH_BAR)
        self.tap(self.HOME_SEARCH_BAR)

    def search_product(self, text):
        """Performs the full product search flow: open explore, tap search bar, enter text."""
        self.open_explore()
        self.open_search()

        box = self.wait_for_element(self.HOME_SEARCH_BAR)
        self.tap(self.HOME_SEARCH_BAR)
        self.clear_and_send_keys(self.HOME_SEARCH_BAR, text)
        self.driver.implicitly_wait(2)

    def find_element(self, locator: Tuple[str, str], timeout: int = 20):
        """Finds a single element using explicit wait. Raises error if not found."""
        try:
            logger.debug(f"Finding element: {locator}")
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            logger.error(f"Element not found: {locator}")
            raise

    def enter_search_text(self, search_text):
        """Opens search and enters text into the search bar."""
        logger.info(f"Entering search text: {search_text}")

        self.open_explore()
        self.open_search()

        logger.info("Waiting for search field")
        search_field = self.wait_for_element(self.HOME_SEARCH_BAR)

        search_field.click()
        search_field.send_keys(search_text)

        self.driver.implicitly_wait(2)

    def choose_first_suggestion(self):
        """Selects the first suggestion from the suggestion list."""
        logger.info("Choosing first suggestion...")
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.suggestion_items)
        )

        items = self.find_elements(self.suggestion_items)

        if not items:
            raise Exception("No suggestion items displayed")

        items[0].click()
        self.driver.implicitly_wait(2)

    def add_first_item(self):
        """Adds the first product from the results list by tapping the add icon."""
        logger.info("Adding first product from list")
        add_btn = self.wait_for_element(self.add_icon_btn)
        self.tap(self.add_icon_btn)
        self.driver.implicitly_wait(2)
