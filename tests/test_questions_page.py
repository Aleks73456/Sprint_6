from selenium import webdriver
from pages.questions_page import QuestionsPage
import pytest
import time
from selenium import webdriver

class TestQuestions:
    driver = None
    expected_answers = [
        "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
        "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
        "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
        "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
        "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
        "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
        "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
        "Да, обязательно. Всем самокатов! И Москве, и Московской области."
    ]
    
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.driver.get('https://qa-scooter.praktikum-services.ru')

    @pytest.mark.parametrize('index, expected_text',enumerate(expected_answers))
    def test_question(self, index, expected_text):
        questions_page = QuestionsPage(self.driver) 
        questions_page.click_button_question(index)
        time.sleep(2)
        actual_text = questions_page.text_button_question(index)
        assert actual_text == expected_text

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 


    
        