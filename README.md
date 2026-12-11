# Task 16: Live population counter (AJAX / dynamic element)
Doc: https://docs.google.com/document/d/1FQNA2p-0B62jvtSBBYJY4VSp333Gd2j1RGpwMaftJVc/edit
Site: https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live

Requirements: Selenium, POM, explicit waits, Expected Conditions and pytest. Use **XPath locators only**.
Print the live world population count to the terminal over and over until the user presses **Ctrl+C**.
Include a pytest HTML report.

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest            # writes reports/report.html
```

## Rules (from the task doc)
- [ ] `.py` files with proper function names and comments
- [ ] pytest HTML report generated (`reports/report.html`)
- [ ] No real credentials committed (use `.env`)
- [ ] Pushed to GitHub, repo URL pasted in the Zen portal
