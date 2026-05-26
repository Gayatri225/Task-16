
import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Website URL
URL = "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"


# Page Object Model Class
class PopulationPage:

    def __init__(self, driver):

        self.driver = driver

        # Explicit Wait
        self.wait = WebDriverWait(driver, 30)

        # XPath Only
        self.population_count_xpath = "//*[contains(@class,'counter') or contains(@class,'odometer') or contains(@class,'rts-counter')]"

    # Open Website
    def open_page(self):

        self.driver.get(URL)

    # Get Population Count
    def get_population_count(self):

        population_element = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, self.population_count_xpath)
            )
        )

        return population_element.text


# Pytest Fixture
@pytest.fixture
def driver():

    # Launch Chrome Browser
    driver = webdriver.Chrome()

    # Maximize Window
    driver.maximize_window()

    yield driver

    # Close Browser
    driver.quit()


# Test Function
def test_extract_population_count(driver):

    # Create Page Object
    page = PopulationPage(driver)

    # Open Website
    page.open_page()

    print("\nPopulation Count Started...\n")

    # Run for 10 times
    for i in range(10):

        # Get Population Count
        population_count = page.get_population_count()

        # Print in Terminal
        print("Current Population Count :", population_count)

        # Wait for 1 second
        time.sleep(1)

    # Validation
    assert population_count != ""