"""theworldcounts.com live world-population clock (XPath locators only)."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class PopulationPage(BasePage):
    """Page object for the population clock."""

    URL = ("https://www.theworldcounts.com/challenges/planet-earth/"
           "state-of-the-planet/world-population-clock-live")
    COUNTER = (By.XPATH, "//div[contains(@class,'hero-cine__counter')]")
    HEADING = (By.XPATH, "//h1")

    def load(self):
        """Open the page and wait until the counter shows a number."""
        self.open(self.URL)
        self.wait.until(lambda _: self.read_count() > 0)
        return self

    def read_text(self):
        """Counter exactly as displayed, e.g. '8,330,529,636'."""
        return self.find(self.COUNTER).text.strip()

    def read_count(self):
        """Counter as an int (0 while it is still loading)."""
        digits = self.read_text().replace(",", "")
        return int(digits) if digits.isdigit() else 0

    def wait_for_change(self, previous, timeout=10):
        """Wait (explicitly) until the counter differs from previous; return the new value."""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda _: self.read_count() not in (0, previous))
        except TimeoutException:
            return previous
        return self.read_count()
