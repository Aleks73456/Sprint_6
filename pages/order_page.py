
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time

class OrderPage:
    button_header = (By.XPATH, '/html/body/div/div/div/div[1]/div[2]/button[1]') 
    name_text = (By.XPATH, '//input[@placeholder="* Имя"]')
    family_text = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    adress_text = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    list_metro = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    komsomol_metro = (By.XPATH, ".//div[text()='Комсомольская']")
    sokolniki_metro = (By.XPATH, ".//div[text()='Сокольники']")
    number = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    button_next = (By.CSS_SELECTOR, '.Button_Middle__1CSJM')
    time_delivery = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    rental_period = (By.XPATH, '/html/body/div/div/div[2]/div[2]/div[2]')
    calendar_click = (By.TAG_NAME, "body")
    one_day = (By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']")
    checkbox_grey = (By.ID, 'grey')
    comment_for_delivery = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    button_order = (By.XPATH, '/html/body/div/div/div[2]/div[3]/button[2]')
    button_yes = (By.XPATH, '/html/body/div/div/div[2]/div[5]/div[2]/button[2]')
    modal_order = (By.CLASS_NAME, 'Order_Modal__YZ-d3')
    modal_order_text = (By.XPATH, '/html/body/div/div/div[2]/div[5]/div[1]')
    button_see_status = (By.XPATH, '/html/body/div/div/div[2]/div[5]/div[2]/button')
    button_down = (By.XPATH, '/html/body/div/div/div/div[4]/div[2]/div[5]/button')

    def __init__(self, driver):
        self.driver = driver

    def click_button_header(self):
        self.driver.find_element(*self.button_header).click()
        

    def set_name_text(self,name):
        self.driver.find_element(*self.name_text).send_keys(name)

    def set_family_text(self,family):
        self.driver.find_element(*self.family_text).send_keys(family)

    def set_adress_text(self,adress):
        self.driver.find_element(*self.adress_text).send_keys(adress)
    
    def set_list_metro(self,metro):
        self.driver.find_element(*self.list_metro).send_keys(metro)

    def set_komsomol_metro(self):
        self.driver.find_element(*self.komsomol_metro).click()

    def set_sokolniki_metro(self):
        self.driver.find_element(*self.sokolniki_metro).click()

    
    def set_number(self,number):
        self.driver.find_element(*self.number).send_keys(number)

    def click_button_next(self):
        self.driver.find_element(*self.button_next).click()
    
    def set_time_delivery(self,times):
        self.driver.find_element(*self.time_delivery).send_keys(times)
    
    def click_calendar(self):
        self.driver.find_element(*self.calendar_click).click()

    def click_rental_period(self):
        self.driver.find_element(*self.rental_period).click()
    

    def click_one_day(self):
        self.driver.find_element(*self.one_day).click()

    def click_checkbox_grey(self):
        self.driver.find_element(*self.checkbox_grey).click()
    
    def set_comment_for_delivery(self,comment):
        self.driver.find_element(*self.comment_for_delivery).send_keys(comment)

    def click_button_order(self):
        self.driver.find_element(*self.button_order).click()

    def click_button_yes(self):
        WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(self.button_yes))
        self.driver.find_element(*self.button_yes).click()

    def check_modal_order(self):
        WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(self.modal_order))
        return self.driver.find_element(*self.modal_order)
    
    def check_modal_order_text(self):
        return self.driver.find_element(*self.modal_order_text).text
    
    def click_button_see_status(self):
        self.driver.find_element(*self.button_see_status).click()
        

    def click_button_down(self):
         button_element = self.driver.find_element(*self.button_down)
         self.driver.execute_script("arguments[0].scrollIntoView();", button_element)
         WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(button_element))
         button_element.click()
        
    
    def complete_order_with_header_button(self,name,family,adress,metro,number,times,comment):
        self.click_button_header()
        self.set_name_text(name)
        self.set_family_text(family)
        self.set_adress_text(adress)
        self.set_list_metro(metro)
        self.set_komsomol_metro()
        self.set_number(number)
        self.click_button_next()
        self.set_time_delivery(times)
        self.click_calendar()
        self.click_rental_period()
        self.click_one_day()
        self.click_checkbox_grey()
        self.set_comment_for_delivery(comment)
        self.click_button_order()
        self.click_button_yes()
        time.sleep(10)


    def complete_order_with_down_button(self,name,family,adress,metro,number,times,comment):
        self.click_button_down()
        self.set_name_text(name)
        self.set_family_text(family)
        self.set_adress_text(adress)
        self.set_list_metro(metro)
        self.set_sokolniki_metro()
        self.set_number(number)
        self.click_button_next()
        self.set_time_delivery(times)
        self.click_calendar()
        self.click_rental_period()
        self.click_one_day()
        self.click_checkbox_grey()
        self.set_comment_for_delivery(comment)
        self.click_button_order()
        self.click_button_yes()
        time.sleep(10)


