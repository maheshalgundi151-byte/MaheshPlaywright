import time

from playwright.sync_api import Page

def test_getCurrentURL(page: Page):
    page.goto("https://www.facebook.com")
    print("Facebook application is open successfully")
    time.sleep(5)
    page.reload()
    time.sleep(5)