"""Tests for the acme library."""

from healio_test_case_repo.acme import Configuration


def test_import() -> None:
    """Test that Configuration can be imported."""
    assert Configuration


def test_configuration_has_getPort() -> None:
    """Test that Configuration has getPort() method, NOT .port property."""
    config = Configuration(port=9000)
    assert config.getPort() == 9000
    assert not hasattr(config, "port") or not isinstance(
        getattr(type(config), "port", None), property
    )


def test_configuration_has_getHost() -> None:
    """Test that Configuration has getHost() method."""
    config = Configuration(host="example.com")
    assert config.getHost() == "example.com"


def test_configuration_defaults() -> None:
    """Test Configuration default values."""
    config = Configuration()
    assert config.getPort() == 8080
    assert config.getHost() == "localhost"
