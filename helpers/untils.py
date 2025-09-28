def prepare_custom_user_data(user_data: dict, custom_field: dict) -> dict:
    modifield_data = user_data.copy()

    for field, value in custom_field.items():
        modifield_data[field] = value

    return modifield_data


def assert_seller_response(response, existing_data, seller_id):
    assert response.id == seller_id, (f"Ожидали получить ID: {seller_id},"
                                      f" но получили {response.id}")

    assert response.company_name == existing_data["company_name"], (f"Ожидали получить "
                                                                    f"company_name: {existing_data.company_name},"
                                                                    f" но получили {response.company_name}")

    assert response.phone == existing_data["phone"], (f"Ожидали получить phone: {existing_data.phone},"
                                                      f" но получили {response.phone}")

    assert response.email == existing_data["email"], (f"Ожидали получить email: {existing_data.email},"
                                                      f" но получили {response.email}")

    assert response.account_number == str(existing_data["account_number"]), (f"Ожидали получить "
                                                                             f"account_number: {existing_data.account_number},"
                                                                             f" но получили {response.account_number}")

    assert response.inn == int(existing_data["inn"]), (f"Ожидали получить inn: {existing_data.inn},"
                                                       f" но получили {response.inn}")

    assert response.bik == int(existing_data["bik"]), (f"Ожидали получить bik: {existing_data.bik},"
                                                       f" но получили {response.bik}")
