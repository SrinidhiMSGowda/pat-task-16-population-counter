"""Task 16 - live population counter checks."""
import re

import pytest

from pages.population_page import PopulationPage


@pytest.fixture(name="page")
def fixture_page(driver):
    """Population clock, loaded."""
    return PopulationPage(driver).load()


def test_counter_visible(page):
    """The counter is visible."""
    assert page.find(PopulationPage.COUNTER).is_displayed()


def test_counter_format(page):
    """The counter shows a comma-grouped number."""
    assert re.fullmatch(r"\d{1,3}(,\d{3})+", page.read_text())


def test_counter_is_realistic(page):
    """World population is between 7 and 10 billion."""
    assert 7_000_000_000 < page.read_count() < 10_000_000_000


def test_counter_increases(page):
    """The value goes up over time (it is live)."""
    first = page.read_count()
    assert page.wait_for_change(first, timeout=15) > first


def test_negative_bad_xpath(page):
    """A wrong XPath finds nothing."""
    assert not page.driver.find_elements("xpath", "//div[@id='no-such-counter']")
