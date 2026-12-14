"""Task 16 - print the live world population until Ctrl+C is pressed.

Run:  python main.py
"""
from selenium import webdriver

from pages.population_page import PopulationPage


def main():
    """Print every new counter value; stop cleanly on Ctrl+C."""
    driver = webdriver.Chrome()
    try:
        page = PopulationPage(driver).load()
        print("Press Ctrl+C to stop.")
        current = page.read_count()
        print(f"World population: {current:,}")
        while True:
            new_value = page.wait_for_change(current)
            if new_value != current:
                current = new_value
                print(f"World population: {current:,}")
    except KeyboardInterrupt:
        print("\nStopped by user.")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
