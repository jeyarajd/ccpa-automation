import os

from playwright.sync_api import Page,expect


def test_learner_can_open_contact_page(page:Page):
    page.goto("/")
    expect(page.get_by_role("banner")).to_have_text("Privacy Request Practice Portal")
    expect(page.get_by_role("heading"), level = 1).to_have_text("Contact details")

