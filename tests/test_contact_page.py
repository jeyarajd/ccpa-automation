import re

from playwright.sync_api import Page,expect
from pages.contact_page import ContactPage


def test_learner_can_continue_to_request_page(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.fill_contact_details("Test", "User", "test_user_001@example.com", "8989876765")
    request = contact.click_continue_button()
    expect(page).to_have_url(re.compile(r"/request$"))
    expect(request.heading).to_have_text("Request details")

def test_contact_page_mandatory_field_check(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.click_continue_button()
    expect(contact.first_name_error).to_have_text("Enter your first name.")
    expect(contact.last_name_error).to_have_text("Enter your last name.")
    expect(contact.email_error).to_have_text("Enter a valid email address.")
    expect(page).to_have_url(re.compile(r"/$"))




