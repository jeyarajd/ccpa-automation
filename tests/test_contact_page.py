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

def test_learner_can_verify_contact_with_email_code(page: Page):
    contact = ContactPage(page)
    contact.open()
    contact.fill_contact_details("Test", "User", "test_user_001@example.com", "8989876765")
    request = contact.click_continue_button()
    expect(page).to_have_url(re.compile(r"/request$"))
    expect(request.heading).to_have_text("Request details")
    request.send_code(channel= "email")

    response = page.request.get("/api/mock/otp")
    expect(response).to_be_ok()
    assert response.json()["verificationCodes"][0]["code"], "No Code in the mock inbox"
    verification_code1 = response.json()["verificationCodes"][0]["code"]
    request.resend_code()
    response2 = page.request.get("/api/mock/otp")
    expect(response2).to_be_ok()
    assert response2.json()["verificationCodes"][0]["code"], "No Code in the mock inbox"
    verification_code2 = response2.json()["verificationCodes"][0]["code"]
    assert verification_code1 != verification_code2
    request.verify_code(verification_code1)
    expect(request.verification_status).to_have_text("Wrong code. Check your mock inbox and try again.")
    request.verify_code(verification_code2)
    expect(request.verification_status).to_have_text("Contact verified. Continue with your request.")




