from playwright.sync_api import APIRequestContext, expect


class MockInbox:

    def __init__(self, api_request_context: APIRequestContext):
        self.api_request_context = api_request_context

    def get_latest_code(self) -> str:
        response = self.api_request_context.get("/api/mock/otp")
        expect(response).to_be_ok()
        if not response.json()["verificationCodes"]:
            raise IndexError("Verification List is empty")
        assert response.json()["verificationCodes"][0]["code"], "No Code in the mock inbox"
        return str(response.json()["verificationCodes"][0]["code"])