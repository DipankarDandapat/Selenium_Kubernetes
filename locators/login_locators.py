from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME    = (By.ID, "username")
    PASSWORD    = (By.ID, "password")
    SUBMIT_BTN  = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MSG = (By.CSS_SELECTOR, ".flash.success")
    ERROR_MSG   = (By.CSS_SELECTOR, ".flash.error")
    LOGOUT_BTN  = (By.CSS_SELECTOR, "a[href='/logout']")
