# Software Quality Engineering Labs

Selenium WebDriver test automation in Python, built up lab by lab: from launching a browser to locating elements, filling forms, handling alerts, waiting for dynamic content, and capturing test evidence.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white)
![Chrome](https://img.shields.io/badge/Browser-Google%20Chrome-4285F4?logo=googlechrome&logoColor=white)
![Labs](https://img.shields.io/badge/Labs-6%20completed-success)

---

## Student Information

| Field | Details |
|---|---|
| **Course** | Software Quality Engineering (SQE) |
| **Student Name** | Muhammad Areeb Shoaib |
| **Registration Number** | BSE-23F-063 |
| **Program** | Bachelor of Software Engineering |
| **Semester / Section** | 5th, Section A |
| **Lab Instructor** | Hassan Raza ([@Hassan-Raza0](https://github.com/Hassan-Raza0)) |
| **University** | Sindh Madressatul Islam University (SMIU), Karachi |

---

## About This Repository

This single repository holds all of my SQE lab work for the semester. Every lab has its own folder, every task has its own subfolder with source code, and every lab has an `Output` folder with screenshots and results that show the scripts actually running.

---

## Labs at a Glance

| Lab | Topic | Key Concepts | Tasks |
|---|---|---|:---:|
| [Lab-01](Lab-01/) | Launch Browser & Navigate URLs | `get()`, `title`, `current_url`, `back()`, `forward()`, `refresh()`, `quit()` | 4 |
| [Lab-02](Lab-02/) | Locating Web Elements | ID, name, class name, tag name, link text, partial link text, CSS selector, XPath | 4 |
| [Lab-03](Lab-03/) | Interacting with Form Elements | `send_keys()`, `clear()`, `click()`, `is_selected()`, `Select` | 4 |
| [Lab-04](Lab-04/) | Handling Alerts & Pop-ups | `switch_to.alert`, `accept()`, `dismiss()`, prompt input | 4 |
| [Lab-05](Lab-05/) | Waiting Mechanisms (Basic) | Implicit wait, explicit wait, `WebDriverWait`, expected conditions | 2 |
| [Lab-06](Lab-06/) | Taking Screenshots | `save_screenshot()`, element screenshots, screenshot on test failure | 3 |

### What each lab covers

<details>
<summary><b>Lab 01: Launch Browser & Navigate URLs</b></summary>

Launch Chrome from Python, open pages, read titles and URLs, move through browser history, refresh, and close the session.

- **Task-01:** Navigate three websites, printing title and URL for each
- **Task-02:** Browser history with `back()` and `forward()`
- **Task-03:** Refresh verification by comparing the title before and after
- **Task-04:** Complete navigation test with a maximized window
</details>

<details>
<summary><b>Lab 02: Locating Web Elements</b></summary>

Practice all eight Selenium locator strategies and when to prefer each.

- **Task-01:** Count all links on Wikipedia using `By.TAG_NAME`
- **Task-02:** Locate a username field using three different strategies
- **Task-03:** Find all text inputs with a CSS selector
- **Task-04:** Locate a table cell (2nd `<td>` in the 3rd `<tr>`) with XPath
</details>

<details>
<summary><b>Lab 03: Interacting with Form Elements</b></summary>

Automate real form interaction and verify the resulting state instead of assuming success.

- **Task-01:** Registration form basics on the DemoQA practice form
- **Task-02:** Checkbox state verification before and after clicking
- **Task-03:** Radio button selection within a group
- **Task-04:** Dropdown selection by visible text, index, and value
</details>

<details>
<summary><b>Lab 04: Handling Alerts & Pop-ups</b></summary>

Switch to JavaScript dialogs, read their text, and respond to them.

- **Task-01:** Handle simple, confirmation, and prompt alerts
- **Task-02:** Verify the result text after dismissing a confirmation
- **Task-03:** Enter a name in a prompt and verify the response
- **Task-04:** Compare page responses to accept vs dismiss
</details>

<details>
<summary><b>Lab 05: Waiting Mechanisms (Basic)</b></summary>

Handle dynamic content reliably with implicit and explicit waits.

- **Task-01:** Explicit waits on the DemoQA dynamic properties page
- **Task-02:** Timing comparison of implicit vs explicit wait, with a short written comparison
</details>

<details>
<summary><b>Lab 06: Taking Screenshots</b></summary>

Capture browser-level and element-level screenshots as test evidence.

- **Task-01:** Save a screenshot for each of three websites
- **Task-02:** Capture a screenshot of only a page header element
- **Task-03:** `unittest` test that saves a timestamped screenshot on failure
</details>

---

## Repository Structure

```text
Software_Quality_Engineering_Labs/
│
├── README.md
│
├── Lab-01/
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-02/
│   ├── Tasks/
│   └── Output/
│
├── Lab-03/
│   ├── Tasks/
│   └── Output/
│
├── Lab-04/
│   ├── Tasks/
│   └── Output/
│
├── Lab-05/
│   ├── Tasks/
│   └── Output/
│
└── Lab-06/
    ├── Tasks/
    └── Output/ ...
```
- **`Tasks/Task-XX/`**: Python source code for that task
- **`Output/screenshots/`**: browser screenshots and visual test evidence, named like `task-01-output-1.png`
- **`Output/results/`**: terminal output, logs, and generated test results

---

## Getting Started

### Prerequisites

- Python 3
- Google Chrome
- An editor such as VS Code

### Setup

```bash
# Clone the repository
git clone https://github.com/areebshoaib1/Software_Quality_Engineering_Labs.git
cd Software_Quality_Engineering_Labs

# (Optional) create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# Install Selenium
python -m pip install -U selenium
```

Selenium Manager downloads the matching ChromeDriver automatically, so no manual driver setup is needed.

### Run a task

```bash
python Lab-01/Tasks/Task-01/<script-name>.py
```

> The scripts use live websites (Google, Wikipedia, DemoQA, and others). If a script fails, the site's HTML may have changed or your connection may be down. Check the locator in Chrome DevTools first.

---

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python 3 | Automation scripting language |
| Selenium WebDriver | Browser automation framework |
| Google Chrome | Browser under test |
| `unittest` | Test structure and failure handling (Lab 06) |
| Git & GitHub | Version control and submission |

---

## Key Takeaways

- Locate first, then act, then **verify**. Never assume an interaction worked.
- Prefer **explicit waits** over fixed `time.sleep()`, and avoid mixing implicit and explicit waits in one test.
- Prefer **relative XPath** and stable locators (ID, name) over brittle absolute paths.
- Screenshots on failure turn a vague "it broke" into reproducible evidence.

---

## Author

**Muhammad Areeb Shoaib**, BSE-23F-063
Software Engineering student, Sindh Madressatul Islam University

GitHub: [@areebshoaib1](https://github.com/areebshoaib1)

---

*Maintained as part of the Software Quality Engineering course under Lab Instructor Hassan Raza.*
