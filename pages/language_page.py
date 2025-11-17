"""
Language Selection Page Object Model
"""
import logging
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LanguagePage(BasePage):
    """Handles Preferred Language + Country selection"""

    INTERNATIONAL_BTN = (AppiumBy.XPATH, "//android.widget.TextView[@text='International']")
    CONTINUE_BTN = (AppiumBy.XPATH, "//android.widget.TextView[@text='Continue']")

    # After continue → homepage search bar must be visible
    HOME_SEARCH_BAR = (AppiumBy.XPATH, "//android.widget.EditText[@text='Search Mumzworld']")


    def __init__(self, driver):
        super().__init__(driver)
        logger.info("Language Page initialized")

    def select_international(self):
        """Select International region"""
        logger.info("Selecting International option")
        self.tap(self.INTERNATIONAL_BTN)

    def click_continue(self):
        """Tap Continue button"""
        logger.info("Clicking Continue")
        self.tap(self.CONTINUE_BTN)

    def is_homepage_loaded(self):
        """Verify Search bar is visible on Homepage"""
        logger.info("Checking if Search bar is visible")
        return self.is_element_visible(self.HOME_SEARCH_BAR, timeout=15)

    def complete_language_flow(self):
        """
        Full flow of selecting language and entering home page
        """
        logger.info(">>> Performing Language Selection flow")

        self.select_international()
        self.click_continue()

        assert self.is_homepage_loaded(), "Homepage did NOT load after continue!"
