from playwright.sync_api import expect


def test_localized_numbered_definition(page):
    expect(page.get_by_text("Definizione A: Questa è la mia definizione.")).to_be_visible()


def test_custom_suffix_and_proof_end(page):
    expect(page.get_by_text("Dimostrazione a: Questa è la mia dimostrazione.")).to_be_visible()
    expect(page.get_by_text("#", exact=True)).to_be_visible()


def test_numbered_custom_named_paragraphs(page):
    expect(page.get_by_text("Problem a: First problem.")).to_be_visible()
    expect(page.get_by_text("Problem b: Second problem.")).to_be_visible()
