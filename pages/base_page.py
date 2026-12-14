"""Base class every page object inherits from.

All waiting is done with WebDriverWait + Expected Conditions (no sleep()).
"""
from selenium.common.exceptions import (NoSuchElementException,
                                        StaleElementReferenceException,
                                        TimeoutException)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Holds the driver and the shared explicit-wait helpers."""

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(
            driver, timeout,
            ignored_exceptions=(StaleElementReferenceException,))

    def open(self, url):
        """Navigate to url."""
        self.driver.get(url)

    @property
    def title(self):
        """Title of the current page."""
        return self.driver.title

    @property
    def current_url(self):
        """URL of the current page."""
        return self.driver.current_url

    def find(self, locator):
        """Wait until the element is visible and return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Wait until at least one element is present and return all matches."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Wait until the element is clickable, then click it."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        """Clear the field and type text into it."""
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def is_visible(self, locator, timeout=None):
        """True if the element becomes visible within timeout seconds."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def wait_for_url_contains(self, fragment, timeout=None):
        """True if the URL contains fragment within timeout seconds."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.url_contains(fragment))
            return True
        except TimeoutException:
            return False
