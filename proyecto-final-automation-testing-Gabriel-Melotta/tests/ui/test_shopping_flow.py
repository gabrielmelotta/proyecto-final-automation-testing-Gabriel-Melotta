import os
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.config import SCREENSHOT_DIR
from utils.logger import logger
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def get_driver(test_name: str):
    options = Options()
    options.add_argument("--headless")  # borrá esta línea si querés ver el navegador
    options.add_argument("--window-size=1280,800")
    driver = webdriver.Chrome(options=options)
    logger.info(f"=== Iniciando test: {test_name} ===")
    return driver


def take_screenshot(driver, test_name: str):
    Path(SCREENSHOT_DIR).mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)
    driver.save_screenshot(filepath)
    logger.error(f"Screenshot guardado: {filepath}")


def login_as_standard_user(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.is_loaded()
    return inventory_page


def test_add_product_to_cart():
    test_name = "test_add_product_to_cart"
    driver = get_driver(test_name)

    try:
        inventory_page = login_as_standard_user(driver)
        cart_page = CartPage(driver)

        inventory_page.add_first_product_to_cart()
        inventory_page.go_to_cart()

        assert cart_page.get_items_count() == 1

    except Exception:
        take_screenshot(driver, test_name)
        raise

    finally:
        logger.info(f"=== Finalizando test: {test_name} ===")
        driver.quit()


def test_complete_checkout_flow():
    test_name = "test_complete_checkout_flow"
    driver = get_driver(test_name)

    try:
        inventory_page = login_as_standard_user(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        inventory_page.add_first_product_to_cart()
        inventory_page.go_to_cart()
        cart_page.go_to_checkout()

        checkout_page.fill_information("Marisa", "Test", "1407")
        checkout_page.finish_order()

        assert "thank you" in checkout_page.get_success_message().lower()

    except Exception:
        take_screenshot(driver, test_name)
        raise

    finally:
        logger.info(f"=== Finalizando test: {test_name} ===")
        driver.quit()


def test_logout_from_inventory():
    test_name = "test_logout_from_inventory"
    driver = get_driver(test_name)

    try:
        inventory_page = login_as_standard_user(driver)
        inventory_page.logout()
        assert "Swag Labs" in driver.title

    except Exception:
        take_screenshot(driver, test_name)
        raise

    finally:
        logger.info(f"=== Finalizando test: {test_name} ===")
        driver.quit()
