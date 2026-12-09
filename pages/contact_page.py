from playwright.sync_api import Page,expect

from pages.request_page import RequestPage


class ContactPage():
    def __init__(self,page: Page):
        self.page = page
        self.heading  = page.get_by_role("heading", level = 1)
        self.practice_guide_link = page.get_by_role("link", name = "Practice guide")
        self.first_name = page.get_by_role("textbox", name="First name")
        self.last_name = page.get_by_role("textbox", name="Last name")
        self.email = page.get_by_role("textbox", name = "Email address")
        self.phone_no = page.get_by_label("Phone number (optional)")
        self.continue_button = page.get_by_role("button", name = "Continue")
        self.first_name_error = page.locator("#firstName-error")
        self.last_name_error = page.locator("#lastName-error")
        self.email_error = page.locator("#email-error")

    def open(self):
        self.page.goto("/")
        expect(self.heading).to_have_text("Contact details")
        return self

    def fill_contact_details(self,first_name, last_name, email, phone_no):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.email.fill(email)
        self.phone_no.fill(phone_no)
        return self

    def click_continue_button(self):
        self.continue_button.click()
        return RequestPage(self.page)