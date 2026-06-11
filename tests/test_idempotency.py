import uuid

import allure

@allure.feature('idempotency')
@allure.story('idempotency')
@allure.testcase('idempotency')
def test_idempotency_key(stripe_client):

    with allure.step('idempotency key'):
        key = str(uuid.uuid4())
    with allure.step('request idempotency key'):
        response = stripe_client.create_charge_idempotent(
            amount=100, currency='usd', source='tok_visa', idempotency_key=key
        )

    with allure.step('request idempotency key2'):
        response2 = stripe_client.create_charge_idempotent(
        amount=100, currency='usd', source='tok_visa', idempotency_key=key)
    with allure.step('check idempotency key'):
        assert response.status_code == 200
        assert response2.status_code == 200
        assert response.json()["id"] == response2.json()["id"]

