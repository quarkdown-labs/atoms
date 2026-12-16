from playwright.sync_api import expect


def test_overridden_labels_are_used(page):
    expect(page.locator("h4[data-decorative]")).to_have_text("Summary")
    expect(page.get_by_text("Claim. Overridden theorem title.")).to_be_visible()


def test_non_overridden_labels_are_preserved(page):
    expect(page.get_by_text("Definition. Default definition title stays intact.")).to_be_visible()
