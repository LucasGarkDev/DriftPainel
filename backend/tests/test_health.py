from app.api.routes.health_routes import health_check


def test_health():
    assert health_check() == {"status": "ok", "service": "DriftPainel API"}
