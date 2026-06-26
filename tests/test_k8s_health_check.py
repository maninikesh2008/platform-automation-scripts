from scripts.k8s_health_check import run_health_check


def test_health_check_returns_zero() -> None:
    assert run_health_check("demo-cluster") == 0
