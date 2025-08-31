from selenium import webdriver
from pages.order_page import OrderPage
import pytest
from selenium import webdriver

class TestOrder:
    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        

    
    @pytest.mark.parametrize("test_method, data", [
        ("header", ('тест','тест','тест1','Комсомольская','782354676890','02.05.2024','тест')),
        ("down", ('тестик','тестик','тест2','Сокольники','782354676891','04.05.2025','тестик'))
    ])
    def test_order_with_header_button(self, test_method, data):
        self.driver.get('https://qa-scooter.praktikum-services.ru')
        order_page = OrderPage(self.driver)
        if test_method == "down":
            order_page.complete_order_with_down_button(*data)
        elif test_method == "header":
            order_page.complete_order_with_header_button(*data)
        element = order_page.check_modal_order()
        assert element.is_displayed() and 'Заказ оформлен' in order_page.check_modal_order_text() 
    
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()