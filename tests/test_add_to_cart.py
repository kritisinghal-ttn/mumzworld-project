import pytest
import allure
from pages.account_page import AccountPage
from pages.add_product import ProductPage
from pages.add_to_cart_page import CartPage
from pages.language_page import LanguagePage
from utils.logger import Logger

logger = Logger.get_logger(__name__)

@allure.title("Add item to cart after login")
@allure.story("Cart Feature")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.cart
def test_add_item_to_cart(driver):

    # ------------------------------
    # Step 1: Language selection
    # ------------------------------
    with allure.step("Select language on first screen"):
        lang = LanguagePage(driver)
        lang.complete_language_flow()

    # ------------------------------
    # Step 2: Login
    # ------------------------------
    with allure.step("Login with valid credentials"):
        account_page = AccountPage(driver)
        account_page.perform_login(
            email="test@gmail.com",
            password="test@123" 
        )

    # ------------------------------
    # Step 3: Initialize pages
    # ------------------------------
    item_list = ProductPage(driver)
    basket = CartPage(driver)

    # ------------------------------
    # Step 4: Search product
    # ------------------------------
    product_name = "Diapers"
    with allure.step(f"Search product: {product_name}"):
        item_list.search_product(product_name)

    # ------------------------------
    # Step 5: Select first suggestion
    # ------------------------------
    with allure.step("Select first item from suggestions"):
        item_list.choose_first_suggestion()

    # ------------------------------
    # Step 6: Add to cart
    # ------------------------------
    with allure.step("Add selected item to cart"):
       item_list.add_first_item()

    # ------------------------------
    # Step 7: Navigate to cart
    # ------------------------------
    with allure.step("Navigate to cart"):
        basket.open_cart()

    # ------------------------------
    # Step 8: Verify
    # ------------------------------
    with allure.step("Verify item is shown in cart"):
        assert basket.cart_has_items(), "Item not found in cart!"
