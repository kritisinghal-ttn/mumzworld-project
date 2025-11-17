from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class CartPage(BasePage):
    """Simple Cart Page rewritten cleanly"""

    # ----------------------------------------
    # Locators
    # ----------------------------------------
    cart_tab_btn = (By.XPATH, "//android.widget.Button[@content-desc='Cart']")
    cart_item_block = (By.ID, "//android.widget.TextView[@text='Checkout']")
    cart_item_title = (By.ID, "com.mumzworld.android:id/cart_item_name")
    checkout_btn = (By.ID, "com.mumzworld.android:id/btnCheckout")
    empty_cart_label = (
        By.XPATH,
        "//android.widget.TextView[contains(@text,'empty') or contains(@text,'Empty')]"
    )

    # ----------------------------------------
    # Actions
    # ----------------------------------------
    def open_cart(self):
        """Tap bottom Cart tab."""
        self.tap(self.cart_tab_btn)
        self.driver.implicitly_wait(2)

    def cart_has_items(self):
        """
        Check if cart contains at least one product.
        """
        self.driver.implicitly_wait(2)
        # If item block exists → cart is not empty
        if self.is_element_visible(self.cart_item_block):
            return True

        # If empty message is present → cart empty
        if self.is_element_visible(self.empty_cart_label):
            return False

        # Default fallback
        return False

    def get_first_item_name(self):
        """Return product name of first cart item."""
        return self.get_text(self.cart_item_title)

    def get_total_items(self):
        """Return count of all products added."""
        items = self.driver.find_elements(*self.cart_item_block)
        return len(items)

    def checkout_available(self):
        """Verify checkout button is visible."""
        return self.is_element_visible(self.checkout_btn)
