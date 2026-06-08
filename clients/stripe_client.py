import httpx
from config import STRIPE_SECRET_KEY, BASE_URL


class StripeClient():
    def __init__(self):
        self.client = httpx.Client(base_url=BASE_URL, auth=(STRIPE_SECRET_KEY, ""), timeout=30 )

    def create_charge(self, amount, currency, source):
        return self.client.post('/charges', data={
            'amount': amount,
            'currency': currency,
            'source': source
        }, )