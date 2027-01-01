# Playwright UI Testing Portfolio

A beginner-friendly collection of Python scripts demonstrating UI automation with
Playwright's synchronous API. The exercises use public demo websites and focus on
form submission, validation, checkboxes, and dropdowns.

## Technologies

- Python
- Playwright for Python (Chromium)

## Scenarios

| Script | Purpose | Expected result |
| --- | --- | --- |
| `registration_test.py` | Fill and submit the DemoQA practice form with fictional data. | A confirmation displays the submitted details and a screenshot is saved. |
| `negative_test.py` | Submit the form without a required first name. | The first name is invalid, no confirmation appears, and a screenshot is saved. |
| `checkbox_test.py` | Check the first checkbox and uncheck the second. | Both checkboxes are visible and have the expected states. |
| `dropdown_test.py` | Select options by value, label, and index. | Each selection has the expected value. |

## Setup

Install Python 3 and create a virtual environment from the project directory:

```shell
python -m venv .venv
```

Activate it:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```shell
# macOS / Linux
source .venv/bin/activate
```

Install the dependency and Chromium:

```shell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run the exercises

Run each script from the project directory:

```shell
python registration_test.py
python negative_test.py
python checkbox_test.py
python dropdown_test.py
```

The scripts run Chromium headlessly, print a success message when their
assertions pass, and exit with an error if an action or assertion fails. The
form scripts overwrite their respective screenshots on a successful run. They
use fictional example data; never enter real personal data into demo websites.

## Screenshot examples

Registration confirmation:

![Registration confirmation](screenshots/registration_result.png)

Required first-name validation:

![Missing first name validation](screenshots/negative_result.png)

## Project structure

```text
playwright-ui-testing/
├── registration_test.py
├── negative_test.py
├── checkbox_test.py
├── dropdown_test.py
├── screenshots/
│   ├── registration_result.png
│   └── negative_result.png
├── README.md
├── requirements.txt
└── .gitignore
```

## Limitations

These exercises depend on external demo websites, their availability, and their
current page layouts. Network problems, site changes, or advertising can cause
failures unrelated to the scripts.

## Possible future improvements

- Organize tests with Pytest and fixtures.
- Introduce a Page Object Model (POM).
- Add Allure Reports.
- Run the suite with GitHub Actions.
