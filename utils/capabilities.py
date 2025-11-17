from appium import webdriver
from appium.options.android import UiAutomator2Options


def create_driver():
    caps = {
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:deviceName": "emulator-5556",
        "appium:appPackage": "com.mumzworld.android",
        "appium:appActivity": "com.mumzworld.android.MainActivity",
        "appium:platformVersion": "12",
        "appium:autoGrantPermissions": True,
        "appium:newCommandTimeout": 300
    }

    options = UiAutomator2Options().load_capabilities(caps)

    driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723",
        options=options
    )

    driver.implicitly_wait(10)
    return driver
