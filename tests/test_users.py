from api.api_client import ApiClient


client = ApiClient()


def test_get_single_user():
    response = client.get_user(2)

    assert response.status_code == 200

    body = response.json()

    assert body["data"]["id"] == 2
    assert body["data"]["first_name"] == "Janet"