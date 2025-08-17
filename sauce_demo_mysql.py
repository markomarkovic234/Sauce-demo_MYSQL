import pymysql
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from time import sleep

def open_site(url):
    driver = webdriver.Chrome(service=Service(), options=webdriver.ChromeOptions())
    driver.maximize_window()
    driver.get(url)
    return driver

def close_browser(driver):
    driver.close()

def get_users_from_db():
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root1234',
        database='testdb'
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT username, password FROM users")
            results = cursor.fetchall()
            return results
    finally:
        connection.close()

@pytest.mark.parametrize("username,password", get_users_from_db())
def test_login(username, password):

    driver = open_site("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys(username)

    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "login-button").click()

    sleep(2)

    current_url = driver.current_url

    assert "inventory.html" in current_url, f"Login failed for user {username}"

    close_browser(driver)