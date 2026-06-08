


def test_create_charge_success(stripe_client):

    response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_visa')
    assert response.status_code == 200
    assert response.json()['status'] == 'succeeded'


def test_tok_visa_declined(stripe_client):
    response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_visa_chargeDeclined')
    assert response.status_code == 402


