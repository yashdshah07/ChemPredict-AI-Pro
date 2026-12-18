"""Run separately with Playwright and a localhost Streamlit server."""

from pathlib import Path

from playwright.sync_api import sync_playwright

screens = Path("docs/screenshots")
screens.mkdir(parents=True, exist_ok=True)
with sync_playwright() as api:
    browser = api.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1450, "height": 1000})
    page.on("pageerror", lambda error: print(error))
    page.goto("http://localhost:8501")
    for title, name in zip(
        [
            "Market overview",
            "Historical analysis",
            "Forecasting",
            "Model performance",
            "Explainable AI",
            "Data & methodology",
        ],
        ["overview", "history", "forecast", "performance", "shap", "sources"],
    ):
        page.get_by_role("button", name=title, exact=True).click(timeout=13000)
        page.get_by_role("heading", name=title, exact=True).wait_for(timeout=6000)
        page.wait_for_timeout(1200)
        assert not page.locator('[data-testid="stException"]').count(), page.locator(
            "body"
        ).inner_text()[:900]
        if name != "sources":
            assert page.locator(".js-plotly-plot").count(), name
        exports = page.get_by_role("button", name="Export").all()
        assert len(exports) == {"forecast": 1, "performance": 2}.get(name, 0)
        for button in exports:
            with page.expect_download(timeout=5000) as info:
                button.click()
            assert info.value.path().stat().st_size > 60
        page.locator(".stMain").evaluate("e=>e.scrollTop=0")
        page.screenshot(path=str(screens / f"{name}.png"))
        print(name, flush=True)
    page.get_by_role("button", name="Market overview", exact=True).click()
    page.set_viewport_size({"width": 390, "height": 844})
    page.wait_for_timeout(1200)
    if page.locator("[data-testid=stSidebarCollapseButton] button").is_visible():
        page.locator("[data-testid=stSidebarCollapseButton] button").click()
    page.locator(".stMain").evaluate("e=>e.scrollTop=0")
    page.wait_for_timeout(650)
    page.screenshot(path=str(screens / "mobile.png"))
    browser.close()
