import allure



@allure.suite('Refunds')
@allure.title('Create refund')
@allure.severity(allure.severity_level.CRITICAL)
def test_refunds(stripe_client):
    AMOUNT = 2000
    with allure.step('Create charge'):

        response = stripe_client.create_charge(amount=AMOUNT, currency='usd', source='tok_visa')
        charge_id = response.json()['id']
    with allure.step('Create refund'):
        response_refund  = stripe_client.create_refund(charge_id)
    with allure.step('Check refund response'):
        assert response_refund.status_code == 200
        assert response_refund.json()["status"] == "succeeded"
        assert response_refund.json()["amount"] == AMOUNT
