def prepare_custom_user_data(user_data: dict, custom_field: dict) -> dict:
    modifield_data = user_data.copy()

    for field, value in custom_field.items():
        modifield_data[field] = value

    return modifield_data


def assert_seller_response(response, existing_data, seller_id):
    assert response.id == seller_id
    assert response.company_name == existing_data["company_name"]
    assert response.phone == existing_data["phone"]
    assert response.email == existing_data["email"]
    assert response.account_number == str(existing_data["account_number"])
    assert response.inn == int(existing_data["inn"])
    assert response.bik == int(existing_data["bik"])
