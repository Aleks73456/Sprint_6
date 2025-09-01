
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class QuestionsPage:
    buttons_question = (By.CLASS_NAME, 'accordion__button')
    text_question = (By.CLASS_NAME, 'accordion__panel')
    element = (By.CLASS_NAME, "Home_FAQ__3uVm4")


    def __init__(self, driver):
        self.driver = driver

    def click_button_question(self,index):
         self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*self.element))
         buttons = self.driver.find_elements(*self.buttons_question)
         buttons[index].click()

    def text_button_question(self,index):
        WebDriverWait(self.driver, 10).until(
        EC.presence_of_all_elements_located(self.text_question))
        text = self.driver.find_elements(*self.text_question)
        return text[index].text
    
    

    
    