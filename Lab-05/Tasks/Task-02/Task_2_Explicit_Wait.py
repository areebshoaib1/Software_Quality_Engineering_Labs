from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start = time.time()

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    end = time.time()

    print("Explicit Wait")
    print("Button:", btn.text)
    print("Time taken:", round(end - start, 2), "seconds")

finally:
    driver.quit()