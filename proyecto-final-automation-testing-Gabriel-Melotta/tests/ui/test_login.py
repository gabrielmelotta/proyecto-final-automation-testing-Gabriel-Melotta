import os
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.data_loader import load_users_csv
from utils.config import SCREENSHOT_DIR
from utils.logger import logger
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


users = load_users_csv("data/users.csv")

valid_users = [u for u in users if u["is_valid"] == "True"]
invalid_users = [u for u in users if u["is_valid"] == "False"]


def get_driver(test_name: str):
    options = Options()
    options.add_argument("--headless")  # Quitalo si querés ver el navegador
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


def test_login_success_parametrizado():
    test_name = "test_login_success_parametrizado"
    driver = get_driver(test_name)

    try:
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        for user in valid_users:
            login_page.open()
            login_page.login(user["username"], user["password"])
            assert inventory_page.is_loaded()

    except Exception:
        take_screenshot(driver, test_name)
        raise

    finally:
        logger.info(f"=== Finalizando test: {test_name} ===")
        driver.quit()


def test_login_invalid_user():
    test_name = "test_login_invalid_user"
    driver = get_driver(test_name)

    try:
        login_page = LoginPage(driver)
        invalid_user = invalid_users[0]

        login_page.open()
        login_page.login(invalid_user["username"], invalid_user["password"])

        error = login_page.get_error_message()
        assert "error" in error.lower() or "locked out" in error.lower()

    except Exception:
        take_screenshot(driver, test_name)
        raise

    finally:
        logger.info(f"=== Finalizando test: {test_name} ===")
        driver.quit()
