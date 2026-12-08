import os
import re

from playwright.sync_api import Page,expect

from pages import request_page
from pages.contact_page import ContactPage
from pages.request_page import  RequestPage


def test_learner_can_open_contact_page(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.fill_contact_details("Test", "User", "test_user_001@inboxbear.com", "8989876765")
    contact.click_continue_button()
    expect(page).to_have_url(re.compile(r"/request$"))
    expect(RequestPage(page).heading).to_have_text("Request details")

def test_contact_page_mandatory_field_check(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.click_continue_button()
    expect(contact.first_name_error).to_have_text("Enter your first name.")
    expect(contact.last_name_error).to_have_text("Enter your last name.")
    expect(contact.email_error).to_have_text("Enter a valid email address.")




