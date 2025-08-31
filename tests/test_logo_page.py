from selenium import webdriver
from pages.logo_page import LogoPage
from selenium import webdriver

class TestOrder:
    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.driver.get('https://qa-scooter.praktikum-services.ru')

    
    def test_logo_scooter(self):
        logo_page = LogoPage(self.driver)
        logo_page.click_logo_scooter()
        main_page= logo_page.check_main_page()
        assert  main_page.is_displayed()


    def test_logo_yandex(self):
        logo_page = LogoPage(self.driver)
        logo_page.click_logo_yandex()
        dzen_page= logo_page.check_dzen_page()
        assert  'dzen.ru' in dzen_page

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 