import allure




@allure.suite('Charges')
@allure.title('Success with credit card')
@allure.severity(allure.severity_level.CRITICAL)
def test_create_charge_success(stripe_client):

    with allure.step('Create Charge'):

        response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_visa')
    with allure.step('Check the response'):
        assert response.status_code == 200
    with allure.step("Проверяем статус платежа"):
        assert response.json()['status'] == 'succeeded'

@allure.suite('Charges')
@allure.title('Declined with credit card')
@allure.severity(allure.severity_level.CRITICAL)
def test_tok_visa_declined(stripe_client):
    with allure.step('Create Charge'):

        response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_visa_chargeDeclined')
    with allure.step('Check the response'):
        assert response.status_code == 402
        assert response.json()["error"]["code"] == "card_declined"
        assert response.json()["error"]["decline_code"] == "generic_decline"


@allure.suite('Charges')
@allure.title('insufficient_funds')
@allure.severity(allure.severity_level.CRITICAL)
def test_charge_insufficient_funds(stripe_client):
    with allure.step('Create Charge'):
        response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_visa_chargeDeclinedInsufficientFunds')
    with allure.step('Check the response'):
        assert response.status_code == 402
        assert response.json()['error']['decline_code'] == 'insufficient_funds'




@allure.suite('Charges')
@allure.title('expired_card')
@allure.severity(allure.severity_level.CRITICAL)
def test_charge_expired_card(stripe_client):
    with allure.step('Create Charge'):
        response = stripe_client.create_charge(amount=2000, currency='usd', source='tok_chargeDeclinedExpiredCard')
    with allure.step('Check the response'):
        assert response.status_code == 402
        assert response.json()['error']['code'] == 'expired_card'

