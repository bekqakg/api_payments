import allure




@allure.suite("Events")
@allure.title("Событие charge.succeeded существует после создания charge")
@allure.severity(allure.severity_level.CRITICAL)
def test_events(stripe_client):
    AMOUNT= 200

    response_charge = stripe_client.create_charge(amount=AMOUNT, currency='usd', source='tok_visa')
    assert response_charge.status_code == 200

    charge_id = response_charge.json()["id"]
    response_event = stripe_client.list_events(event_type='charge.succeeded')

    events = response_event.json()['data']
    found = False
    for event in events:
        if event['data']['object']['id'] == charge_id:
            assert event['data']['object']['amount'] == AMOUNT
            assert event['data']['object']['currency'] == 'usd'
            break
    assert found, f"Событие для charge {charge_id} не найдено"
