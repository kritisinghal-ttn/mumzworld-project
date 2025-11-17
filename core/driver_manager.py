# core/driver_manager.py

from appium import webdriver
from appium.options.common import AppiumOptions
from utils.capabilities import capabilities

class DriverManager:

    def start_driver(self):
        options = AppiumOptions()
        options.load_capabilities(capabilities)

        url = "http://127.0.0.1:4723"
        self.driver = webdriver.Remote(url, options=options)
        return self.driver

    def stop_driver(self):
        if self.driver:
            self.driver.quit()
