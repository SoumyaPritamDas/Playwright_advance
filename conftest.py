import pytest
from playwright.sync_api import APIRequestContext, Playwright

@pytest.fixture(scope="session")
def base_url() -> str:
    return "https://simple-grocery-store-api.click"

@pytest.fixture
def before_each_test(playwright: Playwright, base_url: str) -> APIRequestContext:
    request_context = playwright.request.new_context(base_url=base_url)
    yield request_context
    request_context.dispose()
