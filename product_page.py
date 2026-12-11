from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        add_button = self.browser.find_element(
            *ProductPageLocators.ADD_TO_BASKET_BUTTON
        )
        add_button.click()

    def should_be_message_about_adding(self):
        assert self.is_element_present(*ProductPageLocators.PRODUCT_NAME), (
            "Product name is not presented"
        )
        assert self.is_element_present(*ProductPageLocators.MESSAGE_ADDED_TO_BASKET), (
            "Message about adding is not presented"
        )

        product_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        message_name = self.browser.find_element(
            *ProductPageLocators.MESSAGE_ADDED_TO_BASKET
        ).text

        assert product_name == message_name, (
            f"Expected product name '{product_name}', but got '{message_name}'"
        )

    def should_be_message_basket_total(self):
        assert self.is_element_present(*ProductPageLocators.PRODUCT_PRICE), (
            "Product price is not presented"
        )
        assert self.is_element_present(*ProductPageLocators.MESSAGE_BASKET_TOTAL), (
            "Message basket total is not presented"
        )

        product_price = self.browser.find_element(
            *ProductPageLocators.PRODUCT_PRICE
        ).text
        basket_total = self.browser.find_element(
            *ProductPageLocators.MESSAGE_BASKET_TOTAL
        ).text

        assert product_price == basket_total, (
            f"Expected basket total '{product_price}', but got '{basket_total}'"
        )
