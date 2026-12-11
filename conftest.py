"""Shared pytest fixtures."""
import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Start Chrome (set HEADLESS=1 to hide the window) and quit after the test."""
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    drv = webdriver.Chrome(options=options)
    drv.maximize_window()
    yield drv
    drv.quit()
