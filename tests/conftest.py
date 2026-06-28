import os
import logging
import pytest
import time
from utilities.driver_manager import DriverManager
from config.config import SCREENSHOT_DIR

log = logging.getLogger("conftest")


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture(scope="function", params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    log.info(f"[SETUP] Browser: {browser}")
    drv = DriverManager.get_driver(browser)
    yield drv
    DriverManager.quit_driver(drv)


@pytest.fixture
def login_data():
    from utilities.test_data_loader import TestDataLoader
    return TestDataLoader.load("login_data.json")


@pytest.fixture
def checkout_data():
    from utilities.test_data_loader import TestDataLoader
    return TestDataLoader.load("checkout_data.json")


# ── Hooks ─────────────────────────────────────────────────────────────────────

def pytest_configure(config):
    config.addinivalue_line("markers", "smoke: smoke test suite")
    config.addinivalue_line("markers", "regression: full regression suite")
    config.addinivalue_line("markers", "sanity: quick sanity checks")
    config.addinivalue_line("markers", "negative: negative / error path tests")


def pytest_collection_modifyitems(session, config, items):
    log.info(f"[COLLECTION] {len(items)} test(s) collected")



def pytest_runtest_teardown(item, nextitem):
    log.info(f"[END]    ◄ {item.nodeid}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        status = "PASSED" if report.passed else ("FAILED" if report.failed else "SKIPPED")
        log.info(f"[RESULT] {status} — {item.nodeid}")

        if report.failed:
            drv = item.funcargs.get("driver")
            if drv:
                os.makedirs(SCREENSHOT_DIR, exist_ok=True)
                path = os.path.join(SCREENSHOT_DIR, f"{item.name}.png")
                drv.save_screenshot(path)
                log.warning(f"[SCREENSHOT] {path}")


def pytest_sessionstart(session):
    session.start_time = time.time()

    log.info("=" * 70)
    log.info("  TEST SESSION STARTED")
    log.info("=" * 70)


def pytest_sessionfinish(session, exitstatus):
    execution_time = time.time() - session.start_time

    hours, rem = divmod(execution_time, 3600)
    minutes, seconds = divmod(rem, 60)

    log.info("=" * 70)
    log.info(f"  TEST SESSION FINISHED  |  Exit status: {exitstatus}")
    log.info(
        f"  Total Execution Time: {int(hours):02d}:"
        f"{int(minutes):02d}:{seconds:05.2f}"
    )
    log.info("=" * 70)
