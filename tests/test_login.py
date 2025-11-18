"""
Mumzworld App - Login Flow Automation
Test: Language Page → Continue → Account Login
"""

import pytest
import allure
import time
import os
from dotenv import load_dotenv
from utils.capabilities import create_driver
from pages.language_page import LanguagePage
from pages.account_page import AccountPage
from utils.logger import Logger

# Load variables from .env file
load_dotenv()

logger = Logger.get_logger(__name__)


@allure.feature("Mumzworld App")
class TestLoginFlow:
    """Test cases for Mumzworld App - Login Flow"""

    @allure.title("Test Successful Login Flow")
    @allure.story("Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login(self):
        """
        Steps:
        1. Launch app
        2. Select International from language screen
        3. Click Continue
        4. Navigate to Account tab
        5. Click Sign In
        6. Enter email & password
        7. Verify login success
        """

        logger.info("=" * 80)
        logger.info("Starting test: test_successful_login")
        logger.info("=" * 80)

        # Launch driver
        driver = create_driver()

        # Initialize pages
        lang = LanguagePage(driver)
        account = AccountPage(driver)

        # ---------- STEP 1: Wait for launch ----------
        with allure.step("App launched - waiting for language page"):
            time.sleep(4)
            logger.info("App launched successfully")

        # ---------- STEP 2: Select International ----------
        with allure.step("Select 'International' language option"):
            lang.select_international()
            logger.info("Selected International")

        # ---------- STEP 3: Click Continue ----------
        with allure.step("Click Continue button"):
            lang.click_continue()
            logger.info("Clicked Continue button")

        # Verify homepage loaded
        with allure.step("Verify HomePage loaded successfully"):
            assert lang.is_homepage_loaded(), "Homepage did not load!"
            logger.info("Homepage loaded successfully")

        # ---------- STEP 4: Open Account Tab ----------
        with allure.step("Navigate to Account tab"):
            account.click_account_tab()
            logger.info("Clicked Account Tab")
            time.sleep(2)

        # ---------- STEP 5: Click Sign In ----------
        with allure.step("Click 'Sign In' button"):
            account.click_sign_in_button()
            logger.info("Clicked Sign In button")

        # ---------- STEP 6: Enter Email ----------
        email = os.getenv("MUMZ_EMAIL")
        with allure.step(f"Enter email: {email}"):
            account.enter_email(email)
            logger.info(f"Entered Email: {email}")

        # ---------- STEP 7: Enter Password ----------
        password = os.getenv("MUMZ_PASSWORD")
        with allure.step("Enter password"):
            account.enter_password(password)
            logger.info("Entered password")

        # ---------- STEP 8: Click Login ----------
        with allure.step("Click Login button"):
            account.click_login()
            logger.info("Clicked Login button")
            time.sleep(4)

        # ---------- STEP 9: Verify Login ----------
        with allure.step("Verify user logged in"):
            assert account.is_user_logged_in(), " Login failed!"
            logger.info("Login successful")

        # Close session
        logger.info("Closing driver session")
        driver.quit()

        logger.info("=" * 80)
        logger.info("Test completed: test_successful_login - PASSED")
        logger.info("=" * 80)
