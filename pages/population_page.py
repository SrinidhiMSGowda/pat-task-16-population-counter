"""theworldcounts population clock."""
from selenium.webdriver.common.by import By  # noqa: F401
from pages.base_page import BasePage


class PopulationPage(BasePage):
    """theworldcounts population clock."""

    COUNTER = None  # TODO: (By.XPATH, '...')

    def read_count(self):
        """Return the current counter text (XPath locator only)."""
        raise NotImplementedError
