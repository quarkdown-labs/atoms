from playwright.sync_api import expect


def test_extend_namedparagraph_wraps_all_blocks(page):
    wrappers = page.locator(".block-wrapper")
    expect(wrappers).to_have_count(2)
    expect(wrappers.nth(0)).to_have_css("background-color", "rgb(240, 244, 255)")
    expect(wrappers.nth(0)).to_contain_text("Definition. A wrapped definition.")
    expect(wrappers.nth(1)).to_have_css("background-color", "rgb(240, 244, 255)")
    expect(wrappers.nth(1)).to_contain_text("Theorem. A wrapped theorem.")


def test_extend_theorem_targets_only_theorems_and_composes(page):
    theorems = page.locator(".theorem-wrapper")
    expect(theorems).to_have_count(1)
    expect(theorems.first).to_have_css("color", "rgb(0, 0, 128)")
    expect(theorems.first).to_contain_text("Theorem. A wrapped theorem.")
    expect(theorems.first.locator(".block-wrapper")).to_have_count(1)
