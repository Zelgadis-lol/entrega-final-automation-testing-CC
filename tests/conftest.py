import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """Guarda el resultado de cada parte del test."""
    resultado = yield
    reporte = resultado.get_result()

    setattr(item, "rep_" + reporte.when, reporte)
