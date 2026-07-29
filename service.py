"""A minimal health-check module for the GhostBusters demo service."""


def health_check():
    """Return the service health status."""
    return {"status": "ok", "service": "ghostbusters-demo-service"}
