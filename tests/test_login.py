import allure
import pytest
from pathlib import Path

from selenium.webdriver.common.by import By

PAGE = Path(__file__).parent.parent / "pages" / "login.html"


@allure.feature("登录")
class TestLogin:

    def open_page(self, driver):
        driver.get(PAGE.as_uri())

    @allure.story("正常登录")
    @allure.title("输入用户名和密码，提示登录成功")
    def test_login_success(self, driver):
        self.open_page(driver)
        driver.find_element(By.ID, "username").send_keys("aimin")
        driver.find_element(By.ID, "password").send_keys("123456")
        driver.find_element(By.ID, "login").click()
        assert driver.find_element(By.ID, "msg").text == "登录成功"

    @allure.story("异常登录")
    @allure.title("密码留空，提示不能为空")
    def test_login_empty_password(self, driver):
        self.open_page(driver)
        driver.find_element(By.ID, "username").send_keys("aimin")
        driver.find_element(By.ID, "login").click()
        assert driver.find_element(By.ID, "msg").text == "用户名或密码不能为空"