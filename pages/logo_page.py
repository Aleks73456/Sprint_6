
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class LogoPage:
    logo_scooter = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR')
    logo_yabdex = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')
    main_page = (By.CLASS_NAME, 'Home_FirstPart__3g6vG')

    def __init__(self, driver):
        self.driver = driver

    def click_logo_scooter(self):
        self.driver.find_element(*self.logo_scooter).click()

    def click_logo_yandex(self):
        self.driver.find_element(*self.logo_yabdex).click()
        


    def check_main_page(self):
        return self.driver.find_element(*self.main_page)
    
    def check_dzen_page(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
        WebDriverWait(self.driver, 10).until(EC.url_contains("dzen.ru"))
        return self.driver.current_url

    
