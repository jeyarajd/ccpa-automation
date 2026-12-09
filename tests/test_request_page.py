
from playwright.sync_api import expect, Page

from api.mock_inbox import MockInbox


def test_learner_can_verify_contact_with_email_code(request_page, page: Page):

    request_page.send_code(channel= "email")

    inbox = MockInbox(page.request)
    verification_code1 = inbox.get_latest_code()
    request_page.resend_code()
    verification_code2 = inbox.get_latest_code()
    assert verification_code1 != verification_code2
    request_page.verify_code(verification_code1)
    expect(request_page.verification_status).to_have_text("Wrong code. Check your mock inbox and try again.")
    request_page.verify_code(verification_code2)
    expect(request_page.verification_status).to_have_text("Contact verified. Continue with your request.")

