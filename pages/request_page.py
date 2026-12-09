from playwright.sync_api import Page, expect


class RequestPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", level=1)
        self.mode_of_verification = page.locator("#delivery-channel")
        self.six_digit_code_textbox=  page.get_by_role("textbox", name="6-digit code")
        self.send_code_button = page.get_by_role("button", name="Send code")
        self.verify_code_button = page.get_by_role("button", name="Verify code")
        self.verification_status = page.locator("#verification-status")
        self.request_type_dropdown = page.get_by_label("Request type")
        self.myself_radio_button = page.get_by_role("radio", name="Myself")
        self.date_of_event = page.get_by_role("textbox", name="Date of the event (optional)")
        self.additional_details_textbox = page.get_by_role("textbox", name="Additional details (optional)")
        self.document_upload = page.get_by_role("button", name="Supporting file (optional)")
        self.resend_code_button = page.get_by_role("button", name="Resend code")

    def send_code(self, channel = "email"):
        self.mode_of_verification.select_option(channel)
        self.send_code_button.click()
        expect(self.six_digit_code_textbox).to_be_visible()
        return self

    def resend_code(self):
        with self.page.expect_response("**/api/practice/send") as response_info:
            self.page.get_by_role("button", name="Resend code").click()
        return self

    def verify_code(self, code):
        self.six_digit_code_textbox.fill(code)
        self.verify_code_button.click()
        return self



