"""What the text of a connection shows (no network, made-up values)."""

import dataclasses
import pprint
from types import SimpleNamespace

import pytest

from cosmodol.connection import CosmosConnection
from cosmodol.trees import CosmosAccount

SECRET = "MADE-UP-VALUE"
USER_INFO = f"user:{SECRET}"
USER_INFO_WITH_SLASH = f"user:p/{SECRET}"
CONNECTION_STRING = (
    "AccountEndpoint=https://name.example.invalid;AccountKey=MADE-UP-VALUE"
)
FIELDS = [
    f.name for f in dataclasses.fields(CosmosConnection) if f.name != "client_kwargs"
]


@dataclasses.dataclass
class _Extended(CosmosConnection):
    """A dataclass gets a repr of its own"""

    extra: int = 0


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
        f"https://{USER_INFO}%40name.example.invalid",
        f"https://{USER_INFO}",
        f"https://{SECRET}?x@name.example.invalid",
        f"https://{SECRET}#x@name.example.invalid",
        f"https://name.example.invalid,{SECRET}",
        f"https://name.example.invalid\nAccountKey:{SECRET}",
        f"https://name.example.invalid/%3Fsig%3D{SECRET}",
        f"https://name.example.invalid/a={SECRET}",
        f"https://name.example.invalid/ {SECRET}",
        f"ftp://name.example.invalid/{SECRET}",
        SECRET.encode(),
        [f"https://name.example.invalid/{SECRET}"],
        {"account_key": SECRET},
    ],
    ids=str,
)
@pytest.mark.parametrize("name", FIELDS)
def test_no_field_shows_a_secret(name, value):
    connection = CosmosConnection(**{name: value})
    extended = _Extended(**{name: value})
    assert SECRET not in repr(extended) and SECRET not in pprint.pformat(extended)
    for text in (repr(connection), str(connection), f"{connection}", f"{[connection]}"):
        assert SECRET not in text


def test_client_options_are_named_without_their_values():
    text = repr(
        CosmosConnection(client_kwargs={"proxies": {"https": SECRET}, "retry_total": 3})
    )
    assert "proxies" in text and "retry_total" in text and SECRET not in text


@pytest.mark.parametrize(
    "options, shown",
    [
        (None, ""),
        ({}, ""),
        ([SECRET], "client_kwargs='***'"),
        (SECRET, "client_kwargs='***'"),
        ({"b": 1, "a": 2}, "client_kwargs=['a', 'b']"),
        ({f"{SECRET}=": 1}, "client_kwargs=['***']"),
        ({1: SECRET}, "client_kwargs=['***']"),
    ],
    ids=str,
)
def test_odd_client_options(options, shown):
    assert repr(CosmosConnection(client_kwargs=options)) == f"CosmosConnection({shown})"


@pytest.mark.parametrize(
    "url",
    [
        "https://name.example.invalid",
        "HTTP://127.0.0.1:10000/devstoreaccount1",
        "https://[::1]:8081/",
        "https://my_host/a/b-c.d~e",
    ],
)
def test_a_plain_address_is_shown(url):
    assert repr(CosmosConnection(endpoint=url)) == f"CosmosConnection(endpoint={url!r})"
    for tail in ("?a=b#c", "#c", "?"):
        assert repr(CosmosConnection(endpoint=url + tail)) == repr(
            CosmosConnection(endpoint=url)
        )


@pytest.mark.parametrize("name", ["credential", "connection_string", "key"])
@pytest.mark.parametrize("value", [SECRET, ""])
def test_a_secret_that_is_set_is_said_to_be_set(name, value):
    assert repr(CosmosConnection(**{name: value})) == f"CosmosConnection({name}='***')"


@pytest.mark.parametrize(
    "url",
    [
        "https://name:sEkR3t",
        "https://name:123456",
        "https://[sEkR3t]",
        "https://n\u00e4me.example.invalid",
    ],
)
def test_what_is_no_plain_address_is_hidden(url):
    assert repr(CosmosConnection(endpoint=url)) == "CosmosConnection(endpoint='***')"


def test_the_options_are_hidden_in_a_dataclass_that_extends_it():
    assert "value" not in repr(_Extended(client_kwargs={"name": "value"}))


def test_nothing_set():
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


@pytest.mark.parametrize(
    "level",
    ["Strong", "BoundedStaleness", "Session", "ConsistentPrefix", "Eventual"],
)
def test_a_known_consistency_level_is_shown(level):
    text = repr(CosmosConnection(consistency_level=level))
    assert text == f"CosmosConnection(consistency_level={level!r})"


@pytest.mark.parametrize(
    "url, shown",
    [
        ("https://name.example.invalid:443/", "https://name.example.invalid:443/"),
        (f"https://{USER_INFO}@name.example.invalid", "***"),
    ],
)
def test_an_account_shows_a_plain_address_only(url, shown):
    client = SimpleNamespace(client_connection=SimpleNamespace(url_connection=url))
    account = CosmosAccount.__new__(CosmosAccount)
    account._client = client
    assert repr(account) == f"CosmosAccount(endpoint={shown!r})"
