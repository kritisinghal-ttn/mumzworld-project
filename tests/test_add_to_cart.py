import pytest
import allure
import os
from dotenv import load_dotenv
from pages.account_page import AccountPage
from pages.add_product import ProductPage
from pages.add_to_cart_page import CartPage
from pages.language_page import LanguagePage
from utils.logger import Logger

import json

with open("data/test_data.json") as f:
    data = json.load(f)

# Load variables from .env file
load_dotenv()
logger = Logger.get_logger(__name__)


@allure.title("Add item to cart after login")
@allure.story("Cart Feature")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.cart
def test_add_item_to_cart(driver):
    logger.info("=" * 80)
    logger.info("Starting test: test_add_item_to_cart")
    logger.info("=" * 80)

    # --------------------------------------------------------
    # Step 1: Language Flow
    # --------------------------------------------------------
    with allure.step("Select language on first screen"):
        logger.info("Starting language selection flow")
        lang = LanguagePage(driver)
        lang.complete_language_flow()
        logger.info("Language selection completed")

    # --------------------------------------------------------
    # Step 2: Login
    # --------------------------------------------------------
    with allure.step("Login with valid credentials"):
        logger.info("Starting login process")
        account_page = AccountPage(driver)

        email = os.getenv("MUMZ_EMAIL")
        password = os.getenv("MUMZ_PASSWORD")

        logger.info(f"Entering email: {email}")
        logger.info("Entering password")

        account_page.perform_login(email=email, password=password)
        logger.info("Login successful (if no error shown)")

    # --------------------------------------------------------
    # Step 3: Initialize pages
    # --------------------------------------------------------
    logger.info("Initializing ProductPage and CartPage classes")
    item_list = ProductPage(driver)
    basket = CartPage(driver)

    # --------------------------------------------------------
    # Step 4: Search product
    # --------------------------------------------------------
    product_name = data["TEST_SEARCH_PRODUCT"]
    with allure.step(f"Search product: {product_name}"):
        logger.info(f"Searching for product: {product_name}")
        item_list.search_product(product_name)

    # --------------------------------------------------------
    # Step 5: Select first suggestion
    # --------------------------------------------------------
    with allure.step("Select first item from suggestions"):
        logger.info("Selecting first product from search suggestions")
        item_list.choose_first_suggestion()

    # --------------------------------------------------------
    # Step 6: Add to cart
    # --------------------------------------------------------
    with allure.step("Add selected item to cart"):
        logger.info("Adding first visible product to cart")
        item_list.add_first_item()

    # --------------------------------------------------------
    # Step 7: Navigate to cart
    # --------------------------------------------------------
    with allure.step("Navigate to cart"):
        logger.info("Opening cart")
        basket.open_cart()

    # --------------------------------------------------------
    # Step 8: Verify item added
    # --------------------------------------------------------
    with allure.step("Verify item is shown in cart"):
        logger.info("Checking whether cart contains items")

        assert basket.cart_has_items(), "Item not found in cart!"
        logger.info("Cart verification successful — item found")

    logger.info("=" * 80)
    logger.info("Test completed: test_add_item_to_cart - PASSED")
    logger.info("=" * 80)
