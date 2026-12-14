# Task 16: Live population counter (AJAX / dynamic element)
Doc: https://docs.google.com/document/d/1FQNA2p-0B62jvtSBBYJY4VSp333Gd2j1RGpwMaftJVc/edit
Site: https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live

Requirements: Selenium, POM, explicit waits, Expected Conditions and pytest. Use **XPath locators only**.
Print the live world population count to the terminal over and over until the user presses **Ctrl+C**.
Include a pytest HTML report.

## Project structure
```
.gitignore
config.py
conftest.py
main.py
pages/base_page.py
pages/population_page.py
pytest.ini
requirements.txt
tests/test_population.py
tests/test_task16.py
```

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # if the project uses credentials - fill it in
python main.py                     # prints the population until you press Ctrl+C
pytest                             # reports/report.html
```

## Notes
- XPath only: `//div[contains(@class,'hero-cine__counter')]`.
