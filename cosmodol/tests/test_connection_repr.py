"""What the text of a connection shows (no network, made-up values)."""

import dataclasses

import pytest

from cosmodol.connection import CosmosConnection

SECRET = "MADE-UP-VALUE"
USER_INFO = f"user:{SECRET}"
USER_INFO_WITH_SLASH = f"user:p/{SECRET}"
CONNECTION_STRING = (
    "AccountEndpoint=https://name.example.invalid;AccountKey=MADE-UP-VALUE"
)
FIELDS = [
    f.name for f in dataclasses.fields(CosmosConnection) if f.name != "client_kwargs"
]


@pytest.mark.parametrize(
    "value",
    [
        SECRET,
        CONNECTION_STRING,
        f"https://name.example.invalid/?sig={SECRET}",
        f"https://name.example.invalid/#{SECRET}",
        f"https://{USER_INFO}@name.example.invalid",
        f"https://{USER_INFO_WITH_SLASH}@name.example.invalid",
        f"https://name.example.invalid;AccountKey={SECRET}",
        {"account_key": SECRET},
    ],
    ids=str,
)
@pytest.mark.parametrize("name", [n for n in FIELDS if n != "consistency_level"])
def test_no_field_shows_a_secret(name, value):
    connection = CosmosConnection(**{name: value})
    for text in (repr(connection), str(connection), f"{connection}", f"{[connection]}"):
        assert SECRET not in text


def test_client_options_are_named_without_their_values():
    text = repr(
        CosmosConnection(client_kwargs={"proxies": {"https": SECRET}, "retry_total": 3})
    )
    assert "proxies" in text and "retry_total" in text and SECRET not in text


def test_the_address_and_the_fields_that_are_set_are_shown():
    text = repr(CosmosConnection(endpoint="https://name.example.invalid/x", key=SECRET))
    assert text == (
        "CosmosConnection(endpoint='https://name.example.invalid/x', key='***')"
    )
    assert repr(CosmosConnection()) == "CosmosConnection()"


def test_an_unsupported_source_is_named_by_its_type():
    with pytest.raises(TypeError, match="from bytes") as error:
        CosmosConnection.from_anything(CONNECTION_STRING.encode())
    assert SECRET not in str(error.value)


def test_a_wrapped_client_has_a_repr():
    connection = CosmosConnection.__new__(CosmosConnection)
    for name in FIELDS:
        setattr(connection, name, None)
    connection.client_kwargs = {}
    assert repr(connection) == "CosmosConnection()"
