from playwright.sync_api import expect


def test_formulas_render_without_katex_errors(page):
    expect(page.locator(".katex")).to_have_count(6)
    expect(page.locator(".katex-error")).to_have_count(0)


def test_rendered_quantities_and_units(page):
    katex_html = page.locator(".katex-html")
    expect(katex_html.nth(0)).to_contain_text("9.81")
    expect(katex_html.nth(0)).to_contain_text("m/s")
    expect(katex_html.nth(1)).to_contain_text("3")
    expect(katex_html.nth(1)).to_contain_text("km/s")
    expect(katex_html.nth(2)).to_contain_text("20")
    expect(katex_html.nth(2)).to_contain_text("25")
    expect(katex_html.nth(2)).to_contain_text("C")
    expect(katex_html.nth(3)).to_contain_text("45")
    expect(katex_html.nth(4)).to_contain_text("10")
    expect(katex_html.nth(4)).to_contain_text("μΩ")
    expect(katex_html.nth(5)).to_contain_text("50%")
