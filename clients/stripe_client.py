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


    def create_refund(self, charge_id: str) -> httpx.Response:
        return self.client.post(
            '/refunds',
            data={'charge': charge_id}
        )

    def create_charge_idempotent(self, amount: int, currency: str, source: str, idempotency_key: str) -> httpx.Response:
        return self.client.post(
            '/charges',
            data={
                'amount': amount,
                'currency': currency,
                'source': source,

            },
            headers={'Idempotency-key': idempotency_key}
        )

    def list_events(self, event_type: str, limit: int = 5 )-> httpx.Response:
        return self.client.get(
            '/events',
            params = {
                'type': event_type,
                'limit': limit
            }
        )