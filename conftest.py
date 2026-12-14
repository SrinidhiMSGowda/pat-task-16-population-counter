"""Shared pytest fixtures."""
import os

import pytest
from selenium import webdriver


def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line(
        "markers", "login: test submits a username/password to the site")


@pytest.fixture
def driver():
    """Start Chrome (HEADLESS=1 hides the window) and quit after the test."""
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1500,900")
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()
