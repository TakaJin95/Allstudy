import pytest
from Pages.WangyiHomePage import WangyiHome_Svc
from selenium import webdriver


@pytest.fixture()
def f():
    print("前置操作")
    yield
    print("后置操作")

@pytest.fixture(scope="session")
def use_driver():
    print("准备driver")
    driver = webdriver.Chrome(executable_path="driver/chromedriver.exe")
    yield driver
    driver.quit()



class Testcases:
    def test_case4(self,f):
        pass

    @pytest.mark.usefixtures("f")
    def test_case5(self):
        pass

    # @pytest.fixture()
    def test_goto_productpage(self,use_driver):
        driver = use_driver
        wangyi = WangyiHome_Svc(driver)
        wangyi.goto_productpage()

    def test_hot_game(self,use_driver):
        driver = use_driver
        wangyi = WangyiHome_Svc(driver)
        wangyi.is_hot_game()



