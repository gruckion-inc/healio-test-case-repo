"""Acme configuration library."""


class Configuration:
    """Application configuration."""

    def __init__(self, port: int = 8080, host: str = "localhost") -> None:
        """Initialize configuration.

        Args:
            port: The port number (default: 8080)
            host: The host address (default: localhost)
        """
        self._port = port
        self._host = host

    def getPort(self) -> int:
        """Return the configured port number."""
        return self._port

    def getHost(self) -> str:
        """Return the configured host address."""
        return self._host

    def getConnectionString(self) -> str:
        """Return the full connection string."""
        return f"{self._host}:{self._port}"
