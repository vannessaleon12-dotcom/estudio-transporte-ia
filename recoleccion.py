from __future__ import annotations
from typing import List


def setup_selenium(headless: bool = True):
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    return webdriver.Chrome(options=options)


def collect_data(driver, url: str, selector: str = "article", timeout: int = 15, max_items: int = 100) -> List[str]:
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    driver.get(url)
    wait = WebDriverWait(driver, timeout)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, selector)))
    elements = driver.find_elements(By.CSS_SELECTOR, selector)
    data = []
    for element in elements[:max_items]:
        text = element.text.strip()
        if text:
            data.append(text)
    return data


def collect_x_search(query_url: str, max_items: int = 100) -> List[str]:
    driver = setup_selenium(headless=True)
    try:
        return collect_data(driver, query_url, selector="article", max_items=max_items)
    finally:
        driver.quit()
