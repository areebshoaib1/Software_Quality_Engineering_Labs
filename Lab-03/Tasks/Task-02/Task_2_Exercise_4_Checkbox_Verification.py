
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    # Locate the first checkbox
    checkbox = driver.find_element(
        By.XPATH, "(//input[@type='checkbox'])[1]"
    )

    # Record initial state
    initial_state = checkbox.is_selected()
    print("Initial State:", initial_state)

    # Click and verify
    checkbox.click()
    after_first_click = checkbox.is_selected()
    print("After First Click:", after_first_click)

    # Click again and verify
    checkbox.click()
    after_second_click = checkbox.is_selected()
    print("After Second Click:", after_second_click)

    # Confirm it returned to its original state
    print("Returned to Original State:",
          after_second_click == initial_state)

finally:
    driver.quit()
