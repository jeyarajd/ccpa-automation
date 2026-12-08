from playwright.sync_api import Page, expect


class RequestPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", level=1)


