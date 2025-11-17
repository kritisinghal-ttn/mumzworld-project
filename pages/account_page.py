"""
Account Page Object Model
"""
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)


class AccountPage(BasePage):
    """Account Page Object Model representing elements and actions on the Account screen."""
    
    # Locators for elements on the Account screen
    ACCOUNT_TAB = (AppiumBy.XPATH, "//android.widget.TextView[@text='Account']")
    
    SIGN_IN_BUTTON = (
        AppiumBy.XPATH,
        '//android.widget.Button[@content-desc="Sign In"]'
    ) 

    EMAIL_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@text="Email"]')

    PASSWORD_FIELD = (
        AppiumBy.XPATH,
        "//android.widget.EditText[@hint='Password']"
    )

    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "auth-primary-action")

    # Locator used to confirm login success
    MY_ORDERS_SECTION = (
        AppiumBy.XPATH,
        '//android.view.ViewGroup[@content-desc="My orders"]/android.view.ViewGroup'
    )
    

    def __init__(self, driver):
        """Initialize AccountPage with driver instance."""
        self.driver = driver
        super().__init__(driver)
        logger.info("Initializing Account Page")
    

    def click_account_tab(self):
        """Tap the Account tab located in the bottom navigation."""
        logger.info("Clicking Account tab")
        self.tap(self.ACCOUNT_TAB)
    
    def click_sign_in_button(self):
        """Tap the Sign In button on the Account screen."""
        logger.info("Clicking Sign In button")
        self.tap(self.SIGN_IN_BUTTON)
    
    def enter_email(self, email):
        """Enter email into the email input field."""
        logger.info("Entering email")
        self.clear_and_send_keys(self.EMAIL_FIELD, email)
    
    def enter_password(self, password: str):
        """Enter password into the password field."""
        logger.info("Entering password")
        self.clear_and_send_keys(self.PASSWORD_FIELD, password)
    
    def click_login(self):
        """Tap the Login button."""
        logger.info("Clicking login button")
        self.tap(self.LOGIN_BUTTON)


    def is_user_logged_in(self) -> bool:
        """Return True if the My Orders section is visible, confirming successful login."""
        logger.info("Checking if user is logged in")
        return self.is_element_visible(self.MY_ORDERS_SECTION, timeout=10)
    

    def perform_login(self, email: str, password: str):
        """Complete login flow by navigating to Account tab, opening Sign In, entering credentials, and submitting."""
        logger.info("Performing complete login flow")
        self.click_account_tab()
        self.click_sign_in_button()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
