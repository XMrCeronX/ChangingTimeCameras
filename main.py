import logging
from datetime import datetime

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from config import Config
from logs.logs import init_logging

from traceback import format_exc


def print_iframes(driver, print_all_attrs=False):
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for iframe in iframes:
        logging.info('')
        logging.info(f"🔍 IFRAME #{iframe.id}:")

        # # Получить ВСЕ возможные атрибуты
        # all_attrs = iframe.get_attribute("outerHTML")
        # logging.info(f"  Полный HTML: {all_attrs[:500]}...\n")

        # Основные атрибуты
        common_attrs = [
            'id', 'name', 'src', 'scrolling', 'class', 'title'
        ]

        for attr in common_attrs:
            value = iframe.get_attribute(attr) or "НЕТ"
            if value != "НЕТ":
                logging.info(f"  {attr}='{value}'")

        if print_all_attrs:
            custom_attrs = iframe.get_property("attributes")
            logging.info(custom_attrs)

        logging.info('')


def create_driver(open_devtools=False):
    options = Options()
    if open_devtools:
        options.add_argument('--auto-open-devtools-for-tabs')

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


def find_config_right_frame(driver, wait):
    mainFrame = wait.until(EC.element_to_be_clickable((By.ID, "mainFrame")))
    driver.switch_to.frame(mainFrame)

    configRightFrame = wait.until(EC.element_to_be_clickable((By.ID, "configRightFrame")))
    driver.switch_to.frame(configRightFrame)


def change_time_camera(driver: WebDriver, wait, url):
    logging.info(f'Start URL \'{url}\'')

    try:
        driver.get(url)
        # 1 вход
        input_password = wait.until(EC.element_to_be_clickable((By.ID, "txtPassword")))
        input_password.send_keys(Config.standard_password)

        btn_login = wait.until(EC.element_to_be_clickable((By.ID, "btnLogin")))
        btn_login.click()

        # 2 подтверждениe (ОК)

        btn_ok = wait.until(EC.element_to_be_clickable((By.ID, "btnOK")))
        btn_ok.click()

        # 3 вошедший в систему

        mu_cfg_home = wait.until(EC.element_to_be_clickable((By.ID, "mu_cfgHome")))
        mu_cfg_home.click()

        # 4 список настроек

        iframe = wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mainFrame")))
        element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[menu_id="timeSet"]')))
        element.click()

        # 5 После Date and time может закинуть на вкладку Часового пояса (Zone)
        # Поэтому если не получается найти дату и время переключаемся на вкладку date and time

        driver.get(Config.page_5)

        try:
            find_config_right_frame(driver, wait)
            # если не получается найти syncComputerTime, то мы точно во вкладке Zone
            label_sync_computer_time = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "label[lk='syncComputerTime']")))
            label_sync_computer_time.click()
        except TimeoutException:
            # переход на вкладку date and time
            # logging.info(f'{format_exc()}')
            logging.info(f'We in \'Zone\' page')

            # поиск find_config_right_frame не нужен т.к уже был найден в блоке try
            a_date_time = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[lk="dateTime"]')))
            a_date_time.click()

        # 6 настройка времени

        driver.get(Config.page_6)

        # print_iframes(driver)

        find_config_right_frame(driver, wait)

        # ввод даты и времени
        txtCtDate = driver.find_element(By.ID, "txtCtDate")
        txtCtDate.clear()
        txtCtTime = driver.find_element(By.ID, "txtCtTime")
        txtCtTime.clear()
        btnSave = wait.until(EC.element_to_be_clickable((By.ID, "btnSave")))

        now = datetime.now()
        formatted_date = now.strftime("%Y-%m-%d")
        formatted_time = now.strftime("%H:%M:%S")

        # logging.info(f'formatted_date={formatted_date}')  # 2026-01-21
        txtCtDate.send_keys(formatted_date)

        # logging.info(f'formatted_time={formatted_time}')  # 15:33:12 (пример для текущего времени)
        txtCtTime.send_keys(formatted_time)

        btnSave.click()
        logging.info(f'Time on camera with IP {url} was updated')
    except TimeoutException:
        # нужные элементы страницы не найдены, попробуйте изменить start_url в Config
        logging.info(f'Necessary page elements were not found, '
                     f'try changing start_url in Config.\n{format_exc()}')


if __name__ == '__main__':
    init_logging()
    driver = create_driver(False)
    wait = WebDriverWait(driver, Config.web_driver_wait)

    change_time_camera(driver, wait, Config.start_url)

    driver.quit()
