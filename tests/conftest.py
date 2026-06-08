import pytest


from clients.stripe_client import StripeClient

@pytest.fixture
def stripe_client():
    return StripeClient()

