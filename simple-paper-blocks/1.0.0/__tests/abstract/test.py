from playwright.sync_api import expect


def test_abstract_headings_and_alignment(page):
    headings = page.locator("h4[data-decorative]")
    expect(headings).to_have_count(2)
    expect(headings.nth(0)).to_have_text("Abstract")
    expect(headings.nth(1)).to_have_text("Abstract")

    first_wrapper = headings.nth(0).locator("xpath=ancestor::div[1]")
    second_wrapper = headings.nth(1).locator("xpath=ancestor::div[1]")
    expect(first_wrapper).to_have_css("text-align", "center")
    expect(second_wrapper).to_have_css("text-align", "end")


def test_abstract_body_content(page):
    expect(page.get_by_text("This is my abstract.")).to_be_visible()
    expect(page.get_by_text("This is my second abstract.")).to_be_visible()
