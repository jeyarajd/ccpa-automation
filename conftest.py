import base64
import os
import pytest
from dotenv import load_dotenv
load_dotenv()   # copies the values in .env into os.environ
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    password = os.environ["CCPA_LEARNING_PASSWORD"]
    token = base64.b64encode(f"learner:{password}".encode()).decode()
    return {**browser_context_args, "extra_http_headers": { "Authorization": f"Basic {token}"}
    }