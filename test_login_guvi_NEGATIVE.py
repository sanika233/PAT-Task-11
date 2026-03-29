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

# TC5 Invalid Login
def test_invalid_login(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    driver.find_element(By.ID, "email").send_keys("test@gmail.com")
    driver.find_element(By.ID, "password").send_keys("test*567")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    print(driver.page_source)

    assert "invalid" in driver.page_source


# TC6 Empty Fields
def test_empty_fields(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    driver.find_element(By.ID, "email").send_keys("")
    driver.find_element(By.ID, "password").send_keys("")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    print(driver.page_source)
    assert "Hey, Did you forgot your password? Try again." in driver.page_source


# TC7 Invalid Email Format
def test_invalid_email_format(setup):
    driver = setup
    driver.get("https://www.guvi.in/")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    driver.find_element(By.ID, "email").send_keys("mtesta@gmail")
    driver.find_element(By.ID, "password").send_keys("test$789")

    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    print(driver.page_source)

    assert "Incorrect Email or Password" in driver.page_source
    driver.quit()