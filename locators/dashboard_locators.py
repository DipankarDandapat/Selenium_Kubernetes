from selenium.webdriver.common.by import By


class DashboardLocators:
    PAGE_TITLE       = (By.CLASS_NAME, "title")
    CART_BADGE       = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK        = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN    = (By.CLASS_NAME, "product_sort_container")
    BURGER_MENU      = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK      = (By.ID, "logout_sidebar_link")
    PRODUCT_NAMES    = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES   = (By.CLASS_NAME, "inventory_item_price")


class SauceDemoLoginLocators:
    USERNAME  = (By.ID, "user-name")
    PASSWORD  = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")


class InventoryLocators:
    ADD_BACKPACK    = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_BIKE_LIGHT  = (By.ID, "add-to-cart-sauce-labs-bike-light")
    CART_BADGE      = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK       = (By.CLASS_NAME, "shopping_cart_link")


class CartLocators:
    CART_ITEMS    = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BTN  = (By.ID, "checkout")
    CONTINUE_BTN  = (By.ID, "continue-shopping")


class CheckoutLocators:
    FIRST_NAME          = (By.ID, "first-name")
    LAST_NAME           = (By.ID, "last-name")
    POSTAL_CODE         = (By.ID, "postal-code")
    CONTINUE_BTN        = (By.ID, "continue")
    FINISH_BTN          = (By.ID, "finish")
    CONFIRMATION_HEADER = (By.CLASS_NAME, "complete-header")
    ITEM_TOTAL          = (By.CLASS_NAME, "summary_subtotal_label")
