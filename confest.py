from pathlib import Path
import allure
import pytest
from slugify import slugify


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extra", [])

    if report.when == "call":

        xfail = hasattr(report, "wasxfail")

        if (report.failed or xfail) and "page" in item.funcargs:

            page = item.funcargs["page"]

            # create folder
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            # file name safe
            screen_file = screenshot_dir / f"{slugify(item.nodeid)}.png"

            # take screenshot
            page.screenshot(path=str(screen_file))

            # attach to Allure (read bytes once)
            with open(screen_file, "rb") as f:
                allure.attach(
                    f.read(),
                    name="Screenshot on Failure",
                    attachment_type=allure.attachment_type.PNG
                )

            # pytest-html attachment (optional)
            pytest_html = item.config.pluginmanager.getplugin("html")

            if pytest_html:
                extra.append(pytest_html.extras.png(str(screen_file)))

        report.extra = extra