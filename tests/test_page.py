from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_page_heading():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(options=options)
    driver.get("data:text/html,<h1>Hello CI</h1>")
    assert driver.find_element("tag name", "h1").text == "Hello CI"
    driver.quit()
