import time

from playwright.sync_api import Page

def test_getCurrentURL(page: Page):
    page.goto("https://www.facebook.com")
    print("Facebook application is open successfully")
    currentURL=page.url
    print("Current URL is: ", currentURL)
    time.sleep(10)