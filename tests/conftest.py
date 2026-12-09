import re

import pytest
from playwright.sync_api import expect, Page

from pages.contact_page import ContactPage


@pytest.fixture()
def  request_page(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.fill_contact_details("Test", "User", "test_user_001@example.com", "8989876765")
    request = contact.click_continue_button()
    expect(page).to_have_url(re.compile(r"/request$"))
    expect(request.heading).to_have_text("Request details")
    return request