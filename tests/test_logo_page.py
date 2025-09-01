from selenium import webdriver
from pages.logo_page import LogoPage
from selenium import webdriver

class TestOrder:
    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()

    
    def test_logo_scooter(self,base_url):
        self.driver.get(base_url)
        logo_page = LogoPage(self.driver)
        logo_page.click_logo_scooter()
        main_page= logo_page.check_main_page()
        assert  main_page.is_displayed()


    def test_logo_yandex(self,base_url):
        self.driver.get(base_url)
        logo_page = LogoPage(self.driver)
        logo_page.click_logo_yandex()
        dzen_page= logo_page.check_dzen_page()
        assert  'dzen.ru' in dzen_page

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 