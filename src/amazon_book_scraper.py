import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


logging.basicConfig(
    filename="logs/automation.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


class AmazonScraper:
    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", False)
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    def open(self, link):   
        logging.info(f"Opening link: {link}")
        self.driver.get(str(link))
        try:
            continue_btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[1]/div[3]/div/div/form/div/div/span/span/button'))
            )
            continue_btn.click()
            logging.info("Clicked continue button")
        except Exception:
            logging.debug("Continue button not found, skipping")

        try:
            book_title = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.ID, 'productTitle'))
            ).text
            logging.info(f"Book title extracted: {book_title.strip()}")

            with open("output/metadata.txt", "a", encoding="utf-8") as f:
                f.write(book_title.strip() + "\n")
        except Exception as e:
            logging.error(f"Failed to extract book title: {e}")

    def close(self):
        self.driver.quit()
        logging.info("Browser closed")
