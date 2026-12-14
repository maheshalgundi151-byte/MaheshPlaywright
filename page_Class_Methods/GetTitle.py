import time

from playwright.sync_api import Page

def test_getCurrentURL(page: Page):
    page.goto("https://www.facebook.com")
    print("Facebook application is open successfully")
    title=page.title()
    print("Title is: ", title)
    time.sleep(5)