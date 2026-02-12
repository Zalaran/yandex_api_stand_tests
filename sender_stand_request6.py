import configuration

import requests

import data6


def get_users_table():

    return requests.get(
        configuration.URL_SERVICE + configuration.USERS_TABLE_PATH, params={"count": 20}
    )


response = get_users_table()

print("Code:", response.status_code)


def post_new_user(body):

    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=body,
        headers=data6.headers,
    )


response = post_new_user(data6.user_body)

print(response.status_code)

print(response.json())
