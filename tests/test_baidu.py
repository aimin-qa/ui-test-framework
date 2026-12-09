import allure


@allure.feature("真实网站")
class TestBaidu:

    @allure.story("首页")
    @allure.title("打开百度首页，标题包含“百度”")
    def test_open_home(self, driver):
        driver.get("https://www.baidu.com")
        assert "百度" in driver.title