import pytest
from utils.capabilities import create_driver

@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()
