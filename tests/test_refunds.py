import allure



@allure.suite('Refunds')
@allure.title('Create refund')
@allure.severity(allure.severity_level.CRITICAL)
def test_refunds(stripe_client):

    with allure.step('Create refund'):
        response = stripe_client.create_charge(100, 'usd', 'tok_visa')
        charge_id = response.json()['id']

        response_refund  = stripe_client.create_refund(charge_id)
        assert response_refund.status_code == 200
        assert response_refund.json()["status"] == "succeeded"
        assert response_refund.json()["amount"] == 100
