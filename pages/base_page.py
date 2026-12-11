"""Base class every page object inherits from."""


class BasePage:
    """Holds the driver and the shared explicit-wait helpers."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        # TODO: create a WebDriverWait here

    def open(self, url):
        """Navigate to url."""
        raise NotImplementedError

    def find(self, locator):
        """Wait until the element is visible and return it (use Expected Conditions, no sleep)."""
        raise NotImplementedError

    def click(self, locator):
        """Wait until clickable, then click."""
        raise NotImplementedError

    def type(self, locator, text):
        """Clear the field and type text."""
        raise NotImplementedError
