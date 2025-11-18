from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    def __init__(self, driver):
        self.driver = driver


# select language to go to homepage
    def click_country_international(self):
        elem = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, "//android.widget.TextView[@text='International']")
            )
        )
        elem.click()
