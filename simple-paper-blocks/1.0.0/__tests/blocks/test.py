from playwright.sync_api import expect


def test_unnumbered_blocks(page):
    expect(page.get_by_text("Definition. This is my definition.")).to_be_visible()
    expect(page.get_by_text("Lemma. This is my lemma.")).to_be_visible()


def test_numbered_theorem_and_proof(page):
    expect(page.get_by_text("Theorem 0.1. This is my theorem.")).to_be_visible()
    expect(page.get_by_text("Proof 0.i. And this is my proof.")).to_be_visible()


def test_proof_end_symbol_is_end_aligned(page):
    qed = page.get_by_text("∎", exact=True)
    expect(qed).to_be_visible()
    expect(qed.locator("xpath=ancestor::div[1]")).to_have_css("text-align", "end")
