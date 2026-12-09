import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# driver 就是"遥控器"。每个用例开始前发一个，用完自动收走。
@pytest.fixture
def driver():
    opts = Options()
    opts.add_argument("--start-maximized")
    opts.add_argument("--disable-gpu")
    d = webdriver.Chrome(options=opts)
    yield d          # 把遥控器交给用例
    d.quit()         # 用例结束，关掉浏览器