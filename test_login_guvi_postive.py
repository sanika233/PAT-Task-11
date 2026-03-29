import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

# TC1 Validate Login URL Navigation
def test_validate_login_url(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    assert "sign-in" in driver.current_url


# TC2 Validate Username & Password Fields
def test_validate_input_fields(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    username = driver.find_element(By.ID, "email")
    password = driver.find_element(By.ID, "password")

    assert username.is_displayed() and username.is_enabled()
    assert password.is_displayed() and password.is_enabled()


# TC3 Validate Submit Button
def test_submit_button(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    submit = driver.find_element(By.ID, "login-btn")
    assert submit.is_enabled()


# TC4 Valid Login
def test_valid_login(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    driver.find_element(By.ID, "email").send_keys("abc@gmail.com")
    driver.find_element(By.ID, "password").send_keys("test*456")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)

    print(driver.current_url)

    assert "https://www.guvi.in/" in driver.current_url

    driver.quit()