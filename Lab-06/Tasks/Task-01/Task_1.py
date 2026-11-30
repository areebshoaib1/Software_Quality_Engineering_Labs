from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    websites = {
        "google": "https://www.google.com",
        "wikipedia": "https://www.wikipedia.org",
        "github": "https://github.com"
    }

    for name, url in websites.items():
        driver.get(url)
        driver.maximize_window()
        time.sleep(2)

        filename = f"{name}_screenshot.png"
        driver.save_screenshot(filename)

        print(f"Screenshot saved: {filename}")

finally:
    driver.quit()