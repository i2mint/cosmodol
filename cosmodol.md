> built 2026-12-29 19:51 UTC from 5af3c45 (master) · cosmodol 0.0.10. Details: build_info.json

# index.html.md

# cosmodol

Azure **Cosmos DB** Data Object Layer — access Cosmos DB through a `dict`-like
[`dol`](https://github.com/i2mint/dol) `Mapping` / `MutableMapping` interface.

To install: `pip install cosmodol`

## Scope

`cosmodol` targets the **NoSQL (Core / SQL) API** of Azure Cosmos DB via the official
[`azure-cosmos`](https://pypi.org/project/azure-cosmos/) Python SDK.

If your Cosmos DB account was provisioned with the **MongoDB API**, use
[`pymongo`](https://pypi.org/project/pymongo/) directly with
[`mongodol`](https://github.com/i2mint/mongodol) — Cosmos’s MongoDB-API accounts speak the
MongoDB wire protocol, and `cosmodol` cannot reach them.

For Azure Blob Storage, see the sibling package
[`azuredol`](https://github.com/i2mint/azuredol).

## Quick start

```python
from cosmodol import cosmos_store

# Single-partition store (simplest)
store = cosmos_store(
    connection_string="AccountEndpoint=https://localhost:8081/;AccountKey=…",
    database="mydb",
    container="mycontainer",
    partition_key_value="my-partition",
)

store["k1"] = {"name": "Alice", "age": 30}
store["k1"]  # → {"id": "k1", "_pk": "my-partition", "name": "Alice", "age": 30}
"k1" in store  # → True
del store["k1"]
```

## See also

- [Architecture (misc/docs/architecture.md)](misc/docs/architecture.md) — the layered design.
- [Design decisions (misc/docs/design_decisions.md)](misc/docs/design_decisions.md) — defaults and rationale.
- [Cosmos DB reference (misc/docs/cosmos_db_reference.md)](misc/docs/cosmos_db_reference.md) — distilled SDK and service facts.
- [`dol`](https://github.com/i2mint/dol) — the underlying data-object-layer toolkit.


# api.html.md

# API reference

| [`cosmodol`](_autosummary/cosmodol.html.md#module-cosmodol)   | Access Azure Cosmos DB (NoSQL/Core API) through a Mapping interface.   |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------|


# _autosummary/cosmodol.html.md

# cosmodol

Access Azure Cosmos DB (NoSQL/Core API) through a Mapping interface.

`cosmodol` exposes Azure Cosmos DB as `dol`-style `Mapping` /
`MutableMapping` interfaces, layered over the official `azure-cosmos` SDK.

Quick start:

```default
from cosmodol import cosmos_store

store = cosmos_store(
    connection_string="AccountEndpoint=https://localhost:8081/;AccountKey=...",
    database="mydb",
    container="mycontainer",
    partition_key_value="tenant-X",
)

store["k1"] = {"name": "Alice", "age": 30}
store["k1"]              # → {"id": "k1", "<pk>": "tenant-X", "name": "Alice", "age": 30}
"k1" in store            # → True
del store["k1"]
```

See `misc/docs/architecture.md` for the layered design.

If your Cosmos account was provisioned with the **MongoDB API**, use `pymongo` +
`mongodol` directly — this package only targets the NoSQL/Core API.

### Functions

| [`resolve_credential`](_autosummary/cosmodol.html.md#cosmodol.resolve_credential)(\*[, credential, ...])         | Resolve a credential into a normalized form that can build a `CosmosClient`.    |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`batch`](_autosummary/cosmodol.html.md#cosmodol.batch)(container, operations, partition_key)       | Transactional batch within one logical partition.                               |
| [`point_contains`](_autosummary/cosmodol.html.md#cosmodol.point_contains)(container, id, partition_key)      | Existence check via point read.                                                 |
| [`point_delete`](_autosummary/cosmodol.html.md#cosmodol.point_delete)(container, id, partition_key, \*)    | Point delete.                                                                   |
| [`point_get`](_autosummary/cosmodol.html.md#cosmodol.point_get)(container, id, partition_key)           | Point read of one item.                                                         |
| [`point_replace`](_autosummary/cosmodol.html.md#cosmodol.point_replace)(container, id, body, ...[, etag])   | Full replace of an item.                                                        |
| [`point_upsert`](_autosummary/cosmodol.html.md#cosmodol.point_upsert)(container, body, \*[, etag])         | Insert-or-replace an item.                                                      |
| [`query`](_autosummary/cosmodol.html.md#cosmodol.query)(container, sql, \*[, parameters, ...])      | Run a SQL query.                                                                |
| [`translate_cosmos_errors`](_autosummary/cosmodol.html.md#cosmodol.translate_cosmos_errors)(\*[, key_arg, ...])       | Decorator: translate Cosmos SDK exceptions into `KeyError` subclasses.          |
| [`validate_cosmos_id`](_autosummary/cosmodol.html.md#cosmodol.validate_cosmos_id)(k)                             | Raise `ValueError` if `k` is not a valid Cosmos item `id`.                      |
| [`add_container`](_autosummary/cosmodol.html.md#cosmodol.add_container)(db_store, name, \*[, ...])          | Create a container named `name` (in the caller's key space) in `db_store`.      |
| [`add_database`](_autosummary/cosmodol.html.md#cosmodol.add_database)(account_store, name, \*[, ...])      | Create database `name` (in the caller's key space).                             |
| [`batch_items`](_autosummary/cosmodol.html.md#cosmodol.batch_items)(store, operations, \*[, ...])         | Transactional batch within the store's partition, in the caller's key space.    |
| [`delete_container`](_autosummary/cosmodol.html.md#cosmodol.delete_container)(db_store, name, \*[, force])     | Drop container `name` (in the caller's key space); `force` empties it first.    |
| [`delete_database`](_autosummary/cosmodol.html.md#cosmodol.delete_database)(account_store, name, \*[, force]) | Drop database `name` (in the caller's key space); `force` drops its containers. |
| [`partition`](_autosummary/cosmodol.html.md#cosmodol.partition)(store, pk_value, \*[, wrap])            | Narrow a `CosmosPartitionedItems` to one partition; zero round-trips.           |
| [`replace_item`](_autosummary/cosmodol.html.md#cosmodol.replace_item)(store, k, v, \*[, etag])             | Full replace of the existing item at key `k`, optionally ETag-conditional.      |
| [`cosmos_store`](_autosummary/cosmodol.html.md#cosmodol.cosmos_store)(\*, database, container[, ...])      | Build a ready-to-use Cosmos store (`CosmosItems` or `CosmosPartitionedItems`).  |
| [`strip_system_fields`](_autosummary/cosmodol.html.md#cosmodol.strip_system_fields)(item)                         | Return `item` with Cosmos system fields removed.                                |

### Classes

| [`CosmosConnection`](_autosummary/cosmodol.html.md#cosmodol.CosmosConnection)([credential, ...])             | Holds a resolved credential and a lazy `CosmosClient`.                      |
|--------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`ResponseHeaders`](_autosummary/cosmodol.html.md#cosmodol.ResponseHeaders)(request_charge, etag)           | Subset of Cosmos response headers we surface for observability.             |
| [`CosmosItems`](_autosummary/cosmodol.html.md#cosmodol.CosmosItems)(container, \*, partition_key_value) | `MutableMapping[str, dict]` over one fixed partition of a Cosmos container. |
| [`CosmosPartitionedItems`](_autosummary/cosmodol.html.md#cosmodol.CosmosPartitionedItems)(container, \*[, ...])    | `MutableMapping[tuple[str, str], dict]` over all partitions of a container. |
| [`CosmosAccount`](_autosummary/cosmodol.html.md#cosmodol.CosmosAccount)([connection, database_factory])   | Mapping of database name → `CosmosDatabase`.                                |
| [`CosmosDatabase`](_autosummary/cosmodol.html.md#cosmodol.CosmosDatabase)(database, \*[, connection, ...]) | Mapping of container name → `ContainerProxy` (or store-wrapped form).       |

### Exceptions

| [`ContainerNotEmptyError`](_autosummary/cosmodol.html.md#cosmodol.ContainerNotEmptyError)   | Raised on `del db_store[name]` when the container has items.                                                      |
|---------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| [`ContainerNotFoundError`](_autosummary/cosmodol.html.md#cosmodol.ContainerNotFoundError)   | Raised when a Cosmos container does not exist.                                                                    |
| [`CosmosThrottleError`](_autosummary/cosmodol.html.md#cosmodol.CosmosThrottleError)      | Wraps `CosmosHttpResponseError` with HTTP 429 (RU exhaustion).                                                    |
| [`DatabaseNotEmptyError`](_autosummary/cosmodol.html.md#cosmodol.DatabaseNotEmptyError)    | Raised on `del account_store[name]` when the database has containers.                                             |
| [`DatabaseNotFoundError`](_autosummary/cosmodol.html.md#cosmodol.DatabaseNotFoundError)    | Raised when a Cosmos database does not exist.                                                                     |
| [`ItemAlreadyExistsError`](_autosummary/cosmodol.html.md#cosmodol.ItemAlreadyExistsError)   | Raised on strict-create attempts when the item already exists.                                                    |
| [`ItemNotFoundError`](_autosummary/cosmodol.html.md#cosmodol.ItemNotFoundError)        | Raised when an item does not exist for a (partition_key, id).                                                     |
| [`KeyMismatchError`](_autosummary/cosmodol.html.md#cosmodol.KeyMismatchError)         | Raised when a written body's `id` (or partition-key value) disagrees with the inferred value (from the dict key). |

### *exception* cosmodol.ContainerNotEmptyError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Raised on `del db_store[name]` when the container has items. See
`misc/docs/design_decisions.md` §8.

### *exception* cosmodol.ContainerNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when a Cosmos container does not exist.

### *class* cosmodol.CosmosAccount(connection=None, `*`, database_factory=None)

Bases: `KvReader`

Mapping of database name → `CosmosDatabase`.

`__setitem__` is disabled — use `cosmodol.add_database(account_store, name, ...)`.
`__delitem__` refuses non-empty databases; use
`cosmodol.delete_database(account_store, name, force=True)`.

### *class* cosmodol.CosmosConnection(credential=None, connection_string=None, endpoint=None, key=None, consistency_level=None, client_kwargs=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Holds a resolved credential and a lazy `CosmosClient`.

This is the dependency-injection seam for the package. Tests construct one pointing
at the emulator without touching any store class.

* **Parameters:**
  * **credential** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – explicit credential object or account-key string.
  * **connection_string** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – full `AccountEndpoint=...;AccountKey=...` string.
  * **endpoint** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Cosmos endpoint URL (with or without credential).
  * **key** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – account master key.
  * **consistency_level** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – optional override; defaults to inheriting the account default.
  * **client_kwargs** ([`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)) – extra kwargs forwarded to `CosmosClient`.

#### *property* client *: CosmosClient*

The lazily-constructed `CosmosClient`. Cached for the connection’s lifetime.

#### *classmethod* from_anything(source)

Convenience: build a `CosmosConnection` from a thing-or-spec.

Accepts:

> - `CosmosConnection` (returned as-is)
> - `CosmosClient` (wrapped without further resolution)
> - `str` (connection string)
> - `dict` (passed as kwargs)
> - `None` (defer to env / AAD)
* **Return type:**
  [`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection)

### *class* cosmodol.CosmosDatabase(database, `*`, connection=None, store_factory=None)

Bases: `KvReader`

Mapping of container name → `ContainerProxy` (or store-wrapped form).

`__setitem__` is disabled — use `cosmodol.add_container(db_store, name, ...)`.
`__delitem__` refuses non-empty containers; use
`cosmodol.delete_container(db_store, name, force=True)`.

* **Parameters:**
  * **database** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`DatabaseProxy`, [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Either an existing `DatabaseProxy`, a database name string (resolved
    via `connection`), or `None` (use `connection.database_name`).
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – `CosmosConnection` (or anything `from_anything` accepts).
  * **store_factory** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – Optional callable `(ContainerProxy) -> Mapping` used to wrap
    the value returned by `__getitem__`. Defaults to passing the
    `ContainerProxy` through.

### *class* cosmodol.CosmosItems(container, `*`, partition_key_value, partition_key_path=None, connection=None, inject_id=True, inject_partition_key=True, strict_keys=True, strip_system_fields=True, record_ru=None)

Bases: `KvPersister`

`MutableMapping[str, dict]` over one fixed partition of a Cosmos container.

Keys are item `id` strings; values are JSON-dict items. The store auto-injects
`id` and the partition-key property on writes.

* **Parameters:**
  * **container** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`ContainerProxy`, [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – An already-built `ContainerProxy` or a `(database, container)`
    tuple / `{"database": ..., "container": ...}` dict to resolve via
    `connection`.
  * **partition_key_value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – The single partition-key value this store is scoped to.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Path of the partition-key property in items (e.g. `"/_pk"`,
    `"/id"`). Read from the container if absent.
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – `CosmosConnection` (or anything `from_anything` accepts).
    Ignored if `container` is a `ContainerProxy`.
  * **inject_id** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, auto-inject `"id"` into bodies on writes.
  * **inject_partition_key** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, auto-inject the partition-key property into bodies.
  * **strict_keys** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Validate `id` chars + length on writes.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Strip `_etag/_ts/_rid/_self/_attachments` from returned items.
  * **record_ru** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`float`](https://docs.python.org/3/builtins/functions.html#float)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]]) – Optional callback `(op_name, ru) -> None` invoked after each
    metal-layer op. Useful for Prometheus / logging.

#### query(sql, `*`, parameters=None)

Run a SQL query scoped to this partition. Yields raw item dicts (no stripping).

SQL addresses the stored documents, so this speaks the leaf’s language on both
ends: ids in the results are Cosmos ids, and documents are as stored. Neither is
passed through any `dol` wrapper around this store.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### *class* cosmodol.CosmosPartitionedItems(container, `*`, partition_key_path=None, connection=None, inject_id=True, inject_partition_key=True, strict_keys=True, strip_system_fields=True, record_ru=None, len_via_query=False, silent_full_scan=False)

Bases: `KvPersister`

`MutableMapping[tuple[str, str], dict]` over all partitions of a container.

Keys are `(partition_key_value, id)` tuples. Use `CosmosItems` instead if you
have a fixed partition.

Iteration is cross-partition; the first call emits a `UserWarning` (silence with
`silent_full_scan=True`). `__len__` is **not** implemented by default; opt-in via
`len_via_query=True`. See `misc/docs/design_decisions.md` §§4, 6.

* **Parameters:**
  * **container** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`ContainerProxy`, [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – As in `CosmosItems`.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Path of the partition-key property in items. Read from the
    container if absent.
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – As in `CosmosItems`.
  * **inject_id** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **inject_partition_key** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **strict_keys** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **record_ru** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`float`](https://docs.python.org/3/builtins/functions.html#float)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]]) – As in `CosmosItems`.
  * **len_via_query** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, `__len__` runs a (cross-partition) COUNT query.
  * **silent_full_scan** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, `__iter__` does not emit the cross-partition warning.

#### query(sql, `*`, parameters=None, partition_key=None, cross_partition=False)

Pass-through to `base.query`: raw Cosmos ids and documents, as for
`CosmosItems.query`; `partition_key` is a stored partition-key value.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### *exception* cosmodol.CosmosThrottleError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Wraps `CosmosHttpResponseError` with HTTP 429 (RU exhaustion).

### *exception* cosmodol.DatabaseNotEmptyError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Raised on `del account_store[name]` when the database has containers. See
`misc/docs/design_decisions.md` §8.

### *exception* cosmodol.DatabaseNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when a Cosmos database does not exist.

### *exception* cosmodol.ItemAlreadyExistsError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised on strict-create attempts when the item already exists.

### *exception* cosmodol.ItemNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when an item does not exist for a (partition_key, id).

### *exception* cosmodol.KeyMismatchError

Bases: [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)

Raised when a written body’s `id` (or partition-key value) disagrees with the
inferred value (from the dict key). See `misc/docs/design_decisions.md` §9.

### *class* cosmodol.ResponseHeaders(request_charge, etag)

Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple)

Subset of Cosmos response headers we surface for observability.

#### request_charge

RU consumed by the operation. `None` when the emulator (which
does not populate this header) was the backend.

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]

#### etag

ETag of the (created / read / replaced) item, when applicable.

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### etag *: [Optional](https://docs.python.org/3/library/typing.html#typing.Optional)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

Alias for field number 1

#### request_charge *: [Optional](https://docs.python.org/3/library/typing.html#typing.Optional)[[float](https://docs.python.org/3/builtins/functions.html#float)]*

Alias for field number 0

### cosmodol.add_container(db_store, name, `*`, partition_key_path='/id', throughput=None, indexing_policy=None, default_ttl=None, unique_key_policy=None, conflict_resolution_policy=None, \*\*extra)

Create a container named `name` (in the caller’s key space) in `db_store`.

Goes through `db_store[name] = <the settings>`, so every layer maps, scopes or
refuses the name as usual; the leaf creates the container from the arguments given
here (the value a layer passes down is ignored).

* **Parameters:**
  * **db_store** – A `CosmosDatabase`, or a `dol` wrapper around one.
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Container name, as `db_store[name]` would take it.
  * **partition_key_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Partition-key path (e.g. `"/id"`, `"/tenantId"`).
    Defaults to `"/id"` per `misc/docs/design_decisions.md` §3.
  * **throughput** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Provisioned RU/s (e.g. 400). `None` uses the database’s
    shared throughput if any, otherwise the account default.
  * **indexing_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **default_ttl** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Standard Cosmos container kwargs.
  * **unique_key_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **conflict_resolution_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **\*\*extra** – Forwarded to `DatabaseProxy.create_container`.
* **Returns:**
  The SDK’s `ContainerProxy`.

### cosmodol.add_database(account_store, name, `*`, throughput=None, \*\*extra)

Create database `name` (in the caller’s key space).

Goes through `account_store[name] = <the settings>` (see `add_container`).
Returns the leaf’s value for it (its `database_factory` output, a
`CosmosDatabase` by default), not `account_store[name]`: a wrapper that does not
expose the new name would otherwise raise after the database was created.

### cosmodol.batch(container, operations, partition_key)

Transactional batch within one logical partition.

* **Parameters:**
  * **operations** ([`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – List of `(op_name, args_tuple, kwargs_dict)` triples. Cosmos op
    names: `"create"`, `"upsert"`, `"replace"`, `"patch"`, `"read"`,
    `"delete"`. ≤ 100 ops, ≤ 1.2 MB total.
  * **partition_key** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – All ops must share this partition-key value.
* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]
* **Returns:**
  List of per-op result dicts as returned by the SDK.

### cosmodol.batch_items(store, operations, `*`, unguarded_patch=False)

Transactional batch within the store’s partition, in the caller’s key space.

Each operation is `(op, key)` or `(op, key, value)` (`op` one of
`BATCH_OPS`), optionally followed by a dict of per-operation SDK keyword arguments
such as `{"if_match_etag": etag}`:

```default
[("upsert", "a", {"v": 1}), ("replace", "b", {"v": 2}), ("delete", "c")]
```

Each `create`/`upsert`/`replace` is collected through `store[k] = v` and each
`delete` through `del store[k]`, so every layer maps, checks or refuses it as
usual; nothing is sent until all operations are collected, then they commit as one
transaction. Bodies get the leaf’s usual `id` / partition-key injection. On a
wrapped store, every key a `read`, `replace`, `patch` or `delete` targets must
be in the store (one point read each), unless an earlier `create`/`upsert` of the
same batch makes it. `read` and `patch` keys are mapped with each layer’s
`_id_of_key`; `patch` operations are refused on a wrapped or subclassed store
unless `unguarded_patch=True` (no layer’s write logic can run for a patch). The SDK’s raw
`(op, args, kwargs)` triples are not accepted here, because the ids inside them are
opaque to any key mapping; use `cosmodol.batch(container, triples, partition_key)`.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### cosmodol.cosmos_store(`*`, database, container, connection=None, credential=None, connection_string=None, endpoint=None, key=None, partition_key_value=None, partition_key_path=None, value_codec=None, strip_system_fields=True)

Build a ready-to-use Cosmos store (`CosmosItems` or `CosmosPartitionedItems`).

The store flavor is chosen based on which partition-key kwarg is passed:

- `partition_key_value=...`  → `CosmosItems` (keys = id strings, fixed partition).
- `partition_key_path=...`   → `CosmosPartitionedItems` (keys = (pk, id) tuples).
- Neither given                → raises `ValueError`.

* **Parameters:**
  * **database** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Database name.
  * **container** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Container name.
  * **connection** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – A `CosmosConnection` (or anything `from_anything` accepts) to
    reuse a client. Mutually exclusive with explicit credential kwargs.
  * **credential** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **connection_string** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **endpoint** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **key** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **partition_key_value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Fixed partition key value → returns `CosmosItems`.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Partition key property path → returns `CosmosPartitionedItems`.
  * **value_codec** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – A decorator that, given a class, returns a wrapped class. Typically
    a partially-applied `dol.wrap_kvs(...)`.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Strip Cosmos system fields from returned items.
* **Returns:**
  A `CosmosItems` or `CosmosPartitionedItems` instance, possibly codec-wrapped.

### cosmodol.delete_container(db_store, name, `*`, force=False)

Drop container `name` (in the caller’s key space); `force` empties it first.

Without `force` this is `del db_store[name]`, which refuses a non-empty container.
With `force=True` every item is deleted, one point delete each, and then the
container is dropped, through `del db_store[name]` so every layer maps, scopes or
refuses it as usual. Not recoverable without a Cosmos backup.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### cosmodol.delete_database(account_store, name, `*`, force=False)

Drop database `name` (in the caller’s key space); `force` drops its containers.

Without `force` this is `del account_store[name]`, which refuses a non-empty
database. Not recoverable without a Cosmos backup.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### cosmodol.partition(store, pk_value, `*`, wrap=None)

Narrow a `CosmosPartitionedItems` to one partition; zero round-trips.

On an unwrapped store this returns a `CosmosItems` sharing the parent’s settings.

A wrapped parent’s transforms cannot be carried onto the child automatically (the
parent’s keys are `(pk, id)` tuples, the child’s are ids), so a wrapped store is
refused unless you say how to wrap the child:

```default
sub = partition(redacted_store, "tenant-1", wrap=my_value_codec)
```

* **Parameters:**
  * **store** – A `CosmosPartitionedItems`, or a `dol` wrapper around one.
  * **pk_value** – The partition-key value, as stored (not passed through any key codec).
  * **wrap** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – Applied to the child store before it is returned. Required when `store`
    is wrapped; `wrap=lambda s: s` explicitly asks for the bare child.
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)

### cosmodol.point_contains(container, id, partition_key)

Existence check via point read. `True/False`. Never raises `KeyError`.

Cheaper than a `SELECT VALUE COUNT(1)` query — ~1 RU vs ≥ 2.3 RU.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`bool`](https://docs.python.org/3/builtins/functions.html#bool), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.point_delete(container, id, partition_key, `*`, etag=None)

Point delete. Raises `ItemNotFoundError` on missing.

* **Return type:**
  [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)

### cosmodol.point_get(container, id, partition_key)

Point read of one item. ~1 RU/KB. Raises `ItemNotFoundError` on missing.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.point_replace(container, id, body, partition_key, `*`, etag=None)

Full replace of an item. With `etag`, performs an If-Match conditional write.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.point_upsert(container, body, `*`, etag=None)

Insert-or-replace an item. `id` and the partition-key value are extracted from
`body`.

#### NOTE
`etag` parameter accepted for symmetry but Cosmos does not honor it on
`upsert_item`; use `point_replace` for ETag-conditional writes.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.query(container, sql, `*`, parameters=None, partition_key=None, cross_partition=False, max_item_count=None)

Run a SQL query. Yields dicts.

Either pass `partition_key=` (cheap, single-partition) or
`cross_partition=True` (RU scales with data). One of the two is required by Cosmos.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### cosmodol.replace_item(store, k, v, `*`, etag=None)

Full replace of the existing item at key `k`, optionally ETag-conditional.

Unlike `store[k] = v` (an upsert), this fails with `ItemNotFoundError` if the item
does not exist, and with a precondition error if `etag` no longer matches.

* **Parameters:**
  * **store** – A `CosmosItems`, or any `dol` wrapper around one. The write goes through
    `store[k] = v`, so every layer maps, checks or refuses it as usual; only the
    leaf’s upsert becomes a replace.
  * **k** – The key, as `store[k]` would take it.
  * **v** – The value, as `store[k] = v` would take it.
  * **etag** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – If given, only replace when the stored item’s `_etag` still equals it.
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  The stored document as Cosmos returned it (leaf form; system fields stripped if the
  leaf strips them).

### cosmodol.resolve_credential(`*`, credential=None, connection_string=None, endpoint=None, key=None)

Resolve a credential into a normalized form that can build a `CosmosClient`.

Cascade (first hit wins):

1. Explicit `credential=` (with `endpoint=` for the URL)
2. Explicit `connection_string=`
3. Explicit `endpoint=` + `key=` (or just `endpoint=` + AAD)
4. Env var `AZURE_COSMOS_CONNECTION_STRING`
5. Env vars `AZURE_COSMOS_ENDPOINT` + `AZURE_COSMOS_KEY`
6. Env var `AZURE_COSMOS_ENDPOINT` alone + `DefaultAzureCredential`

* **Returns:**
  `{"url": "...", "credential": <obj>}`
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – if no source resolves.

### cosmodol.strip_system_fields(item)

Return `item` with Cosmos system fields removed.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

### cosmodol.translate_cosmos_errors(\*, key_arg=0, not_found_cls=<class 'cosmodol.errors.ItemNotFoundError'>, exists_cls=<class 'cosmodol.errors.ItemAlreadyExistsError'>)

Decorator: translate Cosmos SDK exceptions into `KeyError` subclasses.

Auth errors and any other Cosmos errors propagate untouched. HTTP 429 throttling is
wrapped in `CosmosThrottleError` so callers can distinguish it. See
`misc/docs/design_decisions.md` §11.

* **Parameters:**
  * **key_arg** ([`int`](https://docs.python.org/3/builtins/functions.html#int) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Position (int) or name (str) of the key argument in the wrapped
    method’s signature. Used to populate `KeyError(key)`. Default 0; for
    methods the user-facing key is typically at index 1 (`self` at 0).
  * **not_found_cls** ([`type`](https://docs.python.org/3/builtins/functions.html#type)[[`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)]) – Exception class to raise on `CosmosResourceNotFoundError`.
  * **exists_cls** ([`type`](https://docs.python.org/3/builtins/functions.html#type)[[`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)]) – Exception class to raise on `CosmosResourceExistsError`.
* **Return type:**
  [`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)

### cosmodol.validate_cosmos_id(k)

Raise `ValueError` if `k` is not a valid Cosmos item `id`.

Cosmos may accept invalid ids on write but the item then becomes unreachable from
the SDK. We fail loudly at write time. See `misc/docs/cosmos_db_reference.md`
§”id rules”.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### Modules

| [`base`](_autosummary/cosmodol.base.html.md#module-cosmodol.base)             | Close-to-metal CRUD facade for Cosmos DB.                                            |
|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| [`connection`](_autosummary/cosmodol.connection.html.md#module-cosmodol.connection) | Connection-layer for cosmodol.                                                       |
| [`errors`](_autosummary/cosmodol.errors.html.md#module-cosmodol.errors)         | Custom exceptions and error-translation decorator for cosmodol.                      |
| [`ops`](_autosummary/cosmodol.ops.html.md#module-cosmodol.ops)               | Key-taking operations, as free functions over the caller's (possibly wrapped) store. |
| [`recipes`](_autosummary/cosmodol.recipes.html.md#module-cosmodol.recipes)       | Convenience wrappers and factories for cosmodol.                                     |
| [`routing`](_autosummary/cosmodol.routing.html.md#module-cosmodol.routing)       | Route an operation through a wrapped store's own `__setitem__`/`__delitem__`.        |
| [`stores`](_autosummary/cosmodol.stores.html.md#module-cosmodol.stores)         | Mapping stores over a Cosmos DB container.                                           |
| [`testing`](_autosummary/cosmodol.testing.html.md#module-cosmodol.testing)       | Testing helpers for cosmodol — emulator fixture and a minimal in-memory fake.        |
| [`trees`](_autosummary/cosmodol.trees.html.md#module-cosmodol.trees)           | Tree-shaped stores: mapping-of-databases and mapping-of-containers.                  |


# _autosummary/cosmodol.base.html.md

# cosmodol.base

Close-to-metal CRUD facade for Cosmos DB.

Functional layer over `ContainerProxy`. Each function takes the container plus
normalized args and returns `(value, ResponseHeaders)` so callers can observe RU
charges and ETags. The Mapping-shaped stores in `cosmodol.stores` route all their
work through these.

See `misc/docs/architecture.md` Layer A.

### Functions

| [`batch`](_autosummary/cosmodol.base.html.md#cosmodol.base.batch)(container, operations, partition_key)     | Transactional batch within one logical partition.   |
|--------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`point_contains`](_autosummary/cosmodol.base.html.md#cosmodol.base.point_contains)(container, id, partition_key)    | Existence check via point read.                     |
| [`point_delete`](_autosummary/cosmodol.base.html.md#cosmodol.base.point_delete)(container, id, partition_key, \*)  | Point delete.                                       |
| [`point_get`](_autosummary/cosmodol.base.html.md#cosmodol.base.point_get)(container, id, partition_key)         | Point read of one item.                             |
| [`point_replace`](_autosummary/cosmodol.base.html.md#cosmodol.base.point_replace)(container, id, body, ...[, etag]) | Full replace of an item.                            |
| [`point_upsert`](_autosummary/cosmodol.base.html.md#cosmodol.base.point_upsert)(container, body, \*[, etag])       | Insert-or-replace an item.                          |
| [`query`](_autosummary/cosmodol.base.html.md#cosmodol.base.query)(container, sql, \*[, parameters, ...])    | Run a SQL query.                                    |

### Classes

| [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)(request_charge, etag)   | Subset of Cosmos response headers we surface for observability.   |
|------------------------------------------------------------------------------------------|-------------------------------------------------------------------|

### *class* cosmodol.base.ResponseHeaders(request_charge, etag)

Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple)

Subset of Cosmos response headers we surface for observability.

#### request_charge

RU consumed by the operation. `None` when the emulator (which
does not populate this header) was the backend.

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]

#### etag

ETag of the (created / read / replaced) item, when applicable.

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### etag *: [Optional](https://docs.python.org/3/library/typing.html#typing.Optional)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

Alias for field number 1

#### request_charge *: [Optional](https://docs.python.org/3/library/typing.html#typing.Optional)[[float](https://docs.python.org/3/builtins/functions.html#float)]*

Alias for field number 0

### cosmodol.base.batch(container, operations, partition_key)

Transactional batch within one logical partition.

* **Parameters:**
  * **operations** ([`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – List of `(op_name, args_tuple, kwargs_dict)` triples. Cosmos op
    names: `"create"`, `"upsert"`, `"replace"`, `"patch"`, `"read"`,
    `"delete"`. ≤ 100 ops, ≤ 1.2 MB total.
  * **partition_key** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – All ops must share this partition-key value.
* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]
* **Returns:**
  List of per-op result dicts as returned by the SDK.

### cosmodol.base.point_contains(container, id, partition_key)

Existence check via point read. `True/False`. Never raises `KeyError`.

Cheaper than a `SELECT VALUE COUNT(1)` query — ~1 RU vs ≥ 2.3 RU.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`bool`](https://docs.python.org/3/builtins/functions.html#bool), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.base.point_delete(container, id, partition_key, `*`, etag=None)

Point delete. Raises `ItemNotFoundError` on missing.

* **Return type:**
  [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)

### cosmodol.base.point_get(container, id, partition_key)

Point read of one item. ~1 RU/KB. Raises `ItemNotFoundError` on missing.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.base.point_replace(container, id, body, partition_key, `*`, etag=None)

Full replace of an item. With `etag`, performs an If-Match conditional write.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.base.point_upsert(container, body, `*`, etag=None)

Insert-or-replace an item. `id` and the partition-key value are extracted from
`body`.

#### NOTE
`etag` parameter accepted for symmetry but Cosmos does not honor it on
`upsert_item`; use `point_replace` for ETag-conditional writes.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`ResponseHeaders`](_autosummary/cosmodol.base.html.md#cosmodol.base.ResponseHeaders)]

### cosmodol.base.query(container, sql, `*`, parameters=None, partition_key=None, cross_partition=False, max_item_count=None)

Run a SQL query. Yields dicts.

Either pass `partition_key=` (cheap, single-partition) or
`cross_partition=True` (RU scales with data). One of the two is required by Cosmos.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]


# _autosummary/cosmodol.connection.html.md

# cosmodol.connection

Connection-layer for cosmodol.

Owns the expensive resource (`CosmosClient`) and the credential cascade.
See `misc/docs/architecture.md` Layer 0 and `misc/docs/design_decisions.md` §14.

### Functions

| [`resolve_credential`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.resolve_credential)(\*[, credential, ...])   | Resolve a credential into a normalized form that can build a `CosmosClient`.   |
|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|

### Classes

| [`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection)([credential, ...])   | Holds a resolved credential and a lazy `CosmosClient`.   |
|----------------------------------------------------------------------------------------|----------------------------------------------------------|

### *class* cosmodol.connection.CosmosConnection(credential=None, connection_string=None, endpoint=None, key=None, consistency_level=None, client_kwargs=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Holds a resolved credential and a lazy `CosmosClient`.

This is the dependency-injection seam for the package. Tests construct one pointing
at the emulator without touching any store class.

* **Parameters:**
  * **credential** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – explicit credential object or account-key string.
  * **connection_string** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – full `AccountEndpoint=...;AccountKey=...` string.
  * **endpoint** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Cosmos endpoint URL (with or without credential).
  * **key** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – account master key.
  * **consistency_level** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – optional override; defaults to inheriting the account default.
  * **client_kwargs** ([`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)) – extra kwargs forwarded to `CosmosClient`.

#### *property* client *: CosmosClient*

The lazily-constructed `CosmosClient`. Cached for the connection’s lifetime.

#### *classmethod* from_anything(source)

Convenience: build a `CosmosConnection` from a thing-or-spec.

Accepts:

> - `CosmosConnection` (returned as-is)
> - `CosmosClient` (wrapped without further resolution)
> - `str` (connection string)
> - `dict` (passed as kwargs)
> - `None` (defer to env / AAD)
* **Return type:**
  [`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection)

### cosmodol.connection.resolve_credential(`*`, credential=None, connection_string=None, endpoint=None, key=None)

Resolve a credential into a normalized form that can build a `CosmosClient`.

Cascade (first hit wins):

1. Explicit `credential=` (with `endpoint=` for the URL)
2. Explicit `connection_string=`
3. Explicit `endpoint=` + `key=` (or just `endpoint=` + AAD)
4. Env var `AZURE_COSMOS_CONNECTION_STRING`
5. Env vars `AZURE_COSMOS_ENDPOINT` + `AZURE_COSMOS_KEY`
6. Env var `AZURE_COSMOS_ENDPOINT` alone + `DefaultAzureCredential`

* **Returns:**
  `{"url": "...", "credential": <obj>}`
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – if no source resolves.


# _autosummary/cosmodol.errors.html.md

# cosmodol.errors

Custom exceptions and error-translation decorator for cosmodol.

All Azure Cosmos SDK exception handling for the Mapping-shaped methods on close-to-metal
stores funnels through `translate_cosmos_errors` so the auth/throttle vs not-found
distinction stays auditable from one place. See `misc/docs/design_decisions.md` §11.

### Functions

| [`translate_cosmos_errors`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.translate_cosmos_errors)(\*[, key_arg, ...])   | Decorator: translate Cosmos SDK exceptions into `KeyError` subclasses.   |
|------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| [`validate_cosmos_id`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.validate_cosmos_id)(k)                         | Raise `ValueError` if `k` is not a valid Cosmos item `id`.               |

### Classes

| [`MovedToFunction`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.MovedToFunction)(replacement, \*[, reason])   | Class attribute marking a method that moved to a free function.   |
|-----------------------------------------------------------------------------------------------|-------------------------------------------------------------------|

### Exceptions

| [`ContainerNotEmptyError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.ContainerNotEmptyError)   | Raised on `del db_store[name]` when the container has items.                                                      |
|---------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| [`ContainerNotFoundError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.ContainerNotFoundError)   | Raised when a Cosmos container does not exist.                                                                    |
| [`CosmosThrottleError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.CosmosThrottleError)      | Wraps `CosmosHttpResponseError` with HTTP 429 (RU exhaustion).                                                    |
| [`DatabaseNotEmptyError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.DatabaseNotEmptyError)    | Raised on `del account_store[name]` when the database has containers.                                             |
| [`DatabaseNotFoundError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.DatabaseNotFoundError)    | Raised when a Cosmos database does not exist.                                                                     |
| [`ItemAlreadyExistsError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.ItemAlreadyExistsError)   | Raised on strict-create attempts when the item already exists.                                                    |
| [`ItemNotFoundError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.ItemNotFoundError)        | Raised when an item does not exist for a (partition_key, id).                                                     |
| [`KeyMismatchError`](_autosummary/cosmodol.errors.html.md#cosmodol.errors.KeyMismatchError)         | Raised when a written body's `id` (or partition-key value) disagrees with the inferred value (from the dict key). |

### *exception* cosmodol.errors.ContainerNotEmptyError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Raised on `del db_store[name]` when the container has items. See
`misc/docs/design_decisions.md` §8.

### *exception* cosmodol.errors.ContainerNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when a Cosmos container does not exist.

### *exception* cosmodol.errors.CosmosThrottleError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Wraps `CosmosHttpResponseError` with HTTP 429 (RU exhaustion).

### *exception* cosmodol.errors.DatabaseNotEmptyError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Raised on `del account_store[name]` when the database has containers. See
`misc/docs/design_decisions.md` §8.

### *exception* cosmodol.errors.DatabaseNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when a Cosmos database does not exist.

### *exception* cosmodol.errors.ItemAlreadyExistsError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised on strict-create attempts when the item already exists.

### *exception* cosmodol.errors.ItemNotFoundError

Bases: [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)

Raised when an item does not exist for a (partition_key, id).

### *exception* cosmodol.errors.KeyMismatchError

Bases: [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)

Raised when a written body’s `id` (or partition-key value) disagrees with the
inferred value (from the dict key). See `misc/docs/design_decisions.md` §9.

### *class* cosmodol.errors.MovedToFunction(replacement, `*`, reason='')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Class attribute marking a method that moved to a free function.

Instance access raises an `AttributeError` naming the replacement, so
`hasattr(store, name)` is `False` and the error says where to go. Class access
returns the marker itself, which keeps `dol`’s class-wrapping (`delegate_to`
walks `dir(cls)`) working.

### cosmodol.errors.translate_cosmos_errors(\*, key_arg=0, not_found_cls=<class 'cosmodol.errors.ItemNotFoundError'>, exists_cls=<class 'cosmodol.errors.ItemAlreadyExistsError'>)

Decorator: translate Cosmos SDK exceptions into `KeyError` subclasses.

Auth errors and any other Cosmos errors propagate untouched. HTTP 429 throttling is
wrapped in `CosmosThrottleError` so callers can distinguish it. See
`misc/docs/design_decisions.md` §11.

* **Parameters:**
  * **key_arg** ([`int`](https://docs.python.org/3/builtins/functions.html#int) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Position (int) or name (str) of the key argument in the wrapped
    method’s signature. Used to populate `KeyError(key)`. Default 0; for
    methods the user-facing key is typically at index 1 (`self` at 0).
  * **not_found_cls** ([`type`](https://docs.python.org/3/builtins/functions.html#type)[[`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)]) – Exception class to raise on `CosmosResourceNotFoundError`.
  * **exists_cls** ([`type`](https://docs.python.org/3/builtins/functions.html#type)[[`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError)]) – Exception class to raise on `CosmosResourceExistsError`.
* **Return type:**
  [`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)

### cosmodol.errors.validate_cosmos_id(k)

Raise `ValueError` if `k` is not a valid Cosmos item `id`.

Cosmos may accept invalid ids on write but the item then becomes unreachable from
the SDK. We fail loudly at write time. See `misc/docs/cosmos_db_reference.md`
§”id rules”.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/cosmodol.ops.html.md

# cosmodol.ops

Key-taking operations, as free functions over the caller’s (possibly wrapped) store.

Why free functions and not methods: `dol` wraps stores by delegation, so a *method* of a
wrapped store runs bound to the inner leaf and receives the caller’s **outer**, unmapped key
(i2mint/cosmodol#1, i2mint/dol#83). Under a key codec that silently replaced, batch-wrote,
cascade-deleted or created the wrong resource. A free function is handed the outer store
itself, so it can resolve the key through every wrapping layer before touching Cosmos:

```pycon
>>> from dol import KeyCodecs
>>> from cosmodol import CosmosItems, replace_item
>>> from cosmodol.testing import FakeContainerProxy
>>> c = FakeContainerProxy(partition_key_path="/_pk")
>>> view = KeyCodecs.prefixed("app_")(
...     CosmosItems(c, partition_key_value="t", partition_key_path="/_pk")
... )
>>> view["doc1"] = {"v": 1}
>>> _ = c.upsert_item({"id": "doc1", "_pk": "t", "v": "someone else's"})
>>> _ = replace_item(view, "doc1", {"v": 2})
>>> sorted((i, d["v"]) for (_pk, i), d in c._data.items())
[('app_doc1', 2), ('doc1', "someone else's")]
```

The same design is s3dol’s ADR-0011 (keyed capabilities leave the store’s method surface;
destructive ones become free functions). The removed methods now raise an
`AttributeError` that names their replacement here.

How a function honours the wrapper (i2mint/cosmodol#3): every write goes through the
caller’s store itself. A function performs the plain mapping write (`store[k] = v` or
`del store[k]`) on the outer store, after telling the cosmodol leaf, through
`cosmodol.routing`, how to execute the one write that reaches it (a conditional replace,
a batch entry, a cascade, a create). So each layer runs exactly as it does for that
mapping write:

- **Key and value mapping**, `preset=` hooks, `ValueCodecs`: applied by the layers
  themselves, class- and instance-wraps alike.
- **Write guards**: a layer whose `__setitem__`/`__delitem__` refuses (a read-only
  wrapper, `dol.disable_setitem`) refuses the operation too.
- **Scope**: a `filt_iter` scope refuses out-of-scope keys in its `__setitem__` /
  `__delitem__`, now including keys an operation *creates* (batch `create`/`upsert`,
  `add_container`, `add_database`). Operations on *existing* resources also check
  `k in store` through the outer store first (one point read), for wrappers that scope
  only by `__contains__`.
- **Write-through caches** see the value they would see for `store[k] = v`. A cache
  that only fills on reads (`dol.cache_vals`) is stale after any write, mapping or not.
- **A layer that writes another key first** (an index, an audit record), **writes twice,
  or swallows the write** makes the function raise `cosmodol.routing.RedirectError`;
  the leaf refuses any write but the expected one, before acting. An error a layer
  catches is re-raised to the caller.

What remains outside a function’s reach, stated rather than hidden (s3dol ADR-0011 D3a):

- A layer that performs the write in another thread or later (a write-behind buffer)
  escapes the redirect: that write is the leaf’s ordinary upsert or delete, without the
  operation’s semantics (no ETag check, outside a batch’s transaction). The function
  raises `RedirectError`, but cannot undo it. A write of the *same key* from another
  thread or task while the operation is pending is refused (`ConcurrentWriteError`, a
  `RedirectError`), so a layer that writes from a thread the operation waits for cannot
  slip past it. What escapes: a write that lands after the operation has finished, and a
  write through a different leaf object on the same container (`partition()` child, a
  second `CosmosItems`).
- `batch_items` collects its writes through the layers first and commits them as one
  transaction afterwards: a layer that acts after the inner write returns (a write-through
  cache, an audit log) has acted even if the transaction then fails. The error that reaches
  the caller carries a note (`__notes__`) naming the keys the layers had acted on.
- `batch_items`’s `patch` operation has no mapping-write equivalent, so no layer’s
  write logic can run for it; on a wrapped (or subclassed) store it is refused unless
  `unguarded_patch=True`. Its key is still mapped and scope-checked.
- Returned documents (`replace_item`, batch results) are in stored (leaf) form.

### Module Attributes

| [`BATCH_OPS`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.BATCH_OPS)   | Operations `batch_items` accepts, and whether each carries a value.   |
|--------------------------------------------------------------|-----------------------------------------------------------------------|

### Functions

| [`replace_item`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.replace_item)(store, k, v, \*[, etag])             | Full replace of the existing item at key `k`, optionally ETag-conditional.      |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`batch_items`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.batch_items)(store, operations, \*[, ...])         | Transactional batch within the store's partition, in the caller's key space.    |
| [`partition`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.partition)(store, pk_value, \*[, wrap])            | Narrow a `CosmosPartitionedItems` to one partition; zero round-trips.           |
| [`add_container`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.add_container)(db_store, name, \*[, ...])          | Create a container named `name` (in the caller's key space) in `db_store`.      |
| [`delete_container`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.delete_container)(db_store, name, \*[, force])     | Drop container `name` (in the caller's key space); `force` empties it first.    |
| [`add_database`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.add_database)(account_store, name, \*[, ...])      | Create database `name` (in the caller's key space).                             |
| [`delete_database`](_autosummary/cosmodol.ops.html.md#cosmodol.ops.delete_database)(account_store, name, \*[, force]) | Drop database `name` (in the caller's key space); `force` drops its containers. |

### cosmodol.ops.BATCH_OPS *= {'create': True, 'delete': False, 'patch': True, 'read': False, 'replace': True, 'upsert': True}*

Operations `batch_items` accepts, and whether each carries a value.

### cosmodol.ops.add_container(db_store, name, `*`, partition_key_path='/id', throughput=None, indexing_policy=None, default_ttl=None, unique_key_policy=None, conflict_resolution_policy=None, \*\*extra)

Create a container named `name` (in the caller’s key space) in `db_store`.

Goes through `db_store[name] = <the settings>`, so every layer maps, scopes or
refuses the name as usual; the leaf creates the container from the arguments given
here (the value a layer passes down is ignored).

* **Parameters:**
  * **db_store** – A `CosmosDatabase`, or a `dol` wrapper around one.
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Container name, as `db_store[name]` would take it.
  * **partition_key_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Partition-key path (e.g. `"/id"`, `"/tenantId"`).
    Defaults to `"/id"` per `misc/docs/design_decisions.md` §3.
  * **throughput** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Provisioned RU/s (e.g. 400). `None` uses the database’s
    shared throughput if any, otherwise the account default.
  * **indexing_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **default_ttl** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Standard Cosmos container kwargs.
  * **unique_key_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **conflict_resolution_policy** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Standard Cosmos container kwargs.
  * **\*\*extra** – Forwarded to `DatabaseProxy.create_container`.
* **Returns:**
  The SDK’s `ContainerProxy`.

### cosmodol.ops.add_database(account_store, name, `*`, throughput=None, \*\*extra)

Create database `name` (in the caller’s key space).

Goes through `account_store[name] = <the settings>` (see `add_container`).
Returns the leaf’s value for it (its `database_factory` output, a
`CosmosDatabase` by default), not `account_store[name]`: a wrapper that does not
expose the new name would otherwise raise after the database was created.

### cosmodol.ops.batch_items(store, operations, `*`, unguarded_patch=False)

Transactional batch within the store’s partition, in the caller’s key space.

Each operation is `(op, key)` or `(op, key, value)` (`op` one of
`BATCH_OPS`), optionally followed by a dict of per-operation SDK keyword arguments
such as `{"if_match_etag": etag}`:

```default
[("upsert", "a", {"v": 1}), ("replace", "b", {"v": 2}), ("delete", "c")]
```

Each `create`/`upsert`/`replace` is collected through `store[k] = v` and each
`delete` through `del store[k]`, so every layer maps, checks or refuses it as
usual; nothing is sent until all operations are collected, then they commit as one
transaction. Bodies get the leaf’s usual `id` / partition-key injection. On a
wrapped store, every key a `read`, `replace`, `patch` or `delete` targets must
be in the store (one point read each), unless an earlier `create`/`upsert` of the
same batch makes it. `read` and `patch` keys are mapped with each layer’s
`_id_of_key`; `patch` operations are refused on a wrapped or subclassed store
unless `unguarded_patch=True` (no layer’s write logic can run for a patch). The SDK’s raw
`(op, args, kwargs)` triples are not accepted here, because the ids inside them are
opaque to any key mapping; use `cosmodol.batch(container, triples, partition_key)`.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### cosmodol.ops.delete_container(db_store, name, `*`, force=False)

Drop container `name` (in the caller’s key space); `force` empties it first.

Without `force` this is `del db_store[name]`, which refuses a non-empty container.
With `force=True` every item is deleted, one point delete each, and then the
container is dropped, through `del db_store[name]` so every layer maps, scopes or
refuses it as usual. Not recoverable without a Cosmos backup.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### cosmodol.ops.delete_database(account_store, name, `*`, force=False)

Drop database `name` (in the caller’s key space); `force` drops its containers.

Without `force` this is `del account_store[name]`, which refuses a non-empty
database. Not recoverable without a Cosmos backup.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### cosmodol.ops.partition(store, pk_value, `*`, wrap=None)

Narrow a `CosmosPartitionedItems` to one partition; zero round-trips.

On an unwrapped store this returns a `CosmosItems` sharing the parent’s settings.

A wrapped parent’s transforms cannot be carried onto the child automatically (the
parent’s keys are `(pk, id)` tuples, the child’s are ids), so a wrapped store is
refused unless you say how to wrap the child:

```default
sub = partition(redacted_store, "tenant-1", wrap=my_value_codec)
```

* **Parameters:**
  * **store** – A `CosmosPartitionedItems`, or a `dol` wrapper around one.
  * **pk_value** – The partition-key value, as stored (not passed through any key codec).
  * **wrap** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – Applied to the child store before it is returned. Required when `store`
    is wrapped; `wrap=lambda s: s` explicitly asks for the bare child.
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)

### cosmodol.ops.replace_item(store, k, v, `*`, etag=None)

Full replace of the existing item at key `k`, optionally ETag-conditional.

Unlike `store[k] = v` (an upsert), this fails with `ItemNotFoundError` if the item
does not exist, and with a precondition error if `etag` no longer matches.

* **Parameters:**
  * **store** – A `CosmosItems`, or any `dol` wrapper around one. The write goes through
    `store[k] = v`, so every layer maps, checks or refuses it as usual; only the
    leaf’s upsert becomes a replace.
  * **k** – The key, as `store[k]` would take it.
  * **v** – The value, as `store[k] = v` would take it.
  * **etag** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – If given, only replace when the stored item’s `_etag` still equals it.
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  The stored document as Cosmos returned it (leaf form; system fields stripped if the
  leaf strips them).


# _autosummary/cosmodol.recipes.html.md

# cosmodol.recipes

Convenience wrappers and factories for cosmodol.

Layer C of the architecture. Built only by composition over Layer B
(`cosmodol.stores` / `cosmodol.trees`). See `misc/docs/architecture.md` Layer C.

### Functions

| [`cosmos_store`](_autosummary/cosmodol.recipes.html.md#cosmodol.recipes.cosmos_store)(\*, database, container[, ...])   | Build a ready-to-use Cosmos store (`CosmosItems` or `CosmosPartitionedItems`).   |
|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| [`strip_system_fields`](_autosummary/cosmodol.recipes.html.md#cosmodol.recipes.strip_system_fields)(item)                      | Return `item` with Cosmos system fields removed.                                 |

### cosmodol.recipes.cosmos_store(`*`, database, container, connection=None, credential=None, connection_string=None, endpoint=None, key=None, partition_key_value=None, partition_key_path=None, value_codec=None, strip_system_fields=True)

Build a ready-to-use Cosmos store (`CosmosItems` or `CosmosPartitionedItems`).

The store flavor is chosen based on which partition-key kwarg is passed:

- `partition_key_value=...`  → `CosmosItems` (keys = id strings, fixed partition).
- `partition_key_path=...`   → `CosmosPartitionedItems` (keys = (pk, id) tuples).
- Neither given                → raises `ValueError`.

* **Parameters:**
  * **database** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Database name.
  * **container** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Container name.
  * **connection** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – A `CosmosConnection` (or anything `from_anything` accepts) to
    reuse a client. Mutually exclusive with explicit credential kwargs.
  * **credential** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **connection_string** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **endpoint** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **key** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Forwarded to `CosmosConnection`
    when `connection` is None.
  * **partition_key_value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Fixed partition key value → returns `CosmosItems`.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Partition key property path → returns `CosmosPartitionedItems`.
  * **value_codec** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – A decorator that, given a class, returns a wrapped class. Typically
    a partially-applied `dol.wrap_kvs(...)`.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Strip Cosmos system fields from returned items.
* **Returns:**
  A `CosmosItems` or `CosmosPartitionedItems` instance, possibly codec-wrapped.

### cosmodol.recipes.strip_system_fields(item)

Return `item` with Cosmos system fields removed.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)


# _autosummary/cosmodol.routing.html.md

# cosmodol.routing

Route an operation through a wrapped store’s own `__setitem__`/`__delitem__`.

The functions in `cosmodol.ops` need Cosmos semantics a mapping write does not have (a
conditional replace, a transactional batch, a cascading delete, a parameterised create).
Calling the leaf directly skips every wrapping layer’s own write logic: write guards,
write-through caches, `preset=` hooks, scope filters on new keys (i2mint/cosmodol#3).
Instead, an operation *redirects* the leaf: it installs a one-shot handler for one leaf
method, then performs the plain mapping write (`store[k] = v` / `del store[k]`) on the
caller’s outer store. Every layer runs exactly as for that write; when the call reaches the
leaf, the leaf hands its (fully mapped) arguments to the handler instead of doing its usual
upsert or delete.

```pycon
>>> class Leaf(dict):
...     def __setitem__(self, k, v):
...         if (handler := claim(self, "__setitem__", k)) is not None:
...             return handler(k, v)
...         super().__setitem__(k, v)
>>> leaf = Leaf()
>>> with redirect(leaf, "__setitem__", "a", lambda k, v: f"handled {k}={v}") as r:
...     leaf["a"] = 1
>>> r.result, dict(leaf)
('handled a=1', {})
```

The redirect is pinned to the leaf key the operation computed (`dol.inner_most_key`), so a
layer that writes some *other* key first (an index, an audit record) cannot have the
operation’s semantics applied to it: that write is refused instead.

The redirect is held in a `ContextVar`, so it is invisible to other threads and tasks, and
it only applies to the leaf object it names. The flip side is a layer that performs the
write in another thread, or later (a write-behind buffer). Two things are done about it
(i2mint/cosmodol#5):

- While an operation is pending, a write of *the same leaf key* arriving from a context that
  has no redirect (another thread, or a task that did not copy the context) is refused with
  [`ConcurrentWriteError`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.ConcurrentWriteError), before it acts, instead of running as an ordinary upsert or
  > delete outside the operation’s checks. Writes of other keys are not affected, and neither
  > is a write through a *different leaf object* on the same container (a `partition()`
  > child, a second `CosmosItems`): the registry matches leaves by identity.
- A write performed *after* the operation has finished is indistinguishable from any other
  writer’s, so it cannot be refused: the operation raises [`RedirectError`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.RedirectError) when the
  write it asked for never reached the leaf, which is the only signal there is.

```pycon
>>> import threading
>>> started, release = threading.Event(), threading.Event()
>>> def slow(k, v):
...     started.set(); release.wait(5); return "done"
>>> def op():
...     with redirect(leaf, "__setitem__", "a", slow):
...         leaf["a"] = 1
>>> t = threading.Thread(target=op); t.start(); _ = started.wait(5)
>>> try:
...     leaf["a"] = 2  # same key, other thread, while the operation is pending
... except ConcurrentWriteError as e:
...     print("refused")
refused
>>> leaf["b"] = 3  # another key is fine
>>> release.set(); t.join()
```

### Module Attributes

| [`WRITE_METHODS`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.WRITE_METHODS)   | while one is pending on a leaf, any of them called with anything but the expected method and key is refused.   |
|------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|

### Functions

| [`claim`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.claim)(leaf, method, key)             | The handler redirecting `leaf.<method>(key, ...)` right now, or `None`.   |
|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| [`redirect`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.redirect)(leaf, method, key, handler) | Within the block, the call `leaf.<method>(key, ...)` goes to `handler`.   |

### Classes

| [`Redirect`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.Redirect)(leaf, method, key, handler[, ...])   | One pending redirect of `leaf.<method>(key, ...)` to `handler`.   |
|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|

### Exceptions

| [`ConcurrentWriteError`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.ConcurrentWriteError)   | A write of a key arrived from another thread or task while an operation on it was pending.   |
|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| [`RedirectError`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.RedirectError)          | A wrapping layer did not turn one mapping write into exactly one leaf write.                 |

### *exception* cosmodol.routing.ConcurrentWriteError

Bases: [`RedirectError`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.RedirectError)

A write of a key arrived from another thread or task while an operation on it was pending.

### *class* cosmodol.routing.Redirect(leaf, method, key, handler, claimed=False, result=None, error=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One pending redirect of `leaf.<method>(key, ...)` to `handler`.

After the block, `claimed` says whether the write reached the leaf, `result` is
what the handler returned, and `error` what it raised (re-raised by the caller
even if a layer swallowed it).

### *exception* cosmodol.routing.RedirectError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

A wrapping layer did not turn one mapping write into exactly one leaf write.

### cosmodol.routing.WRITE_METHODS *= ('_\_setitem_\_', '_\_delitem_\_')*

while one is pending on a leaf, any of them called
with anything but the expected method and key is refused.

* **Type:**
  The leaf methods a redirect guards

### cosmodol.routing.claim(leaf, method, key)

The handler redirecting `leaf.<method>(key, ...)` right now, or `None`.

Called by a leaf at the top of each of its `WRITE_METHODS`. The returned callable
runs the handler and records its result or error.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]

### cosmodol.routing.redirect(leaf, method, key, handler)

Within the block, the call `leaf.<method>(key, ...)` goes to `handler`.

Any other write call on `leaf` within the block (another method, another key, or
the same call a second time) raises `RedirectError` before touching anything: one
mapping write was expected to reach the leaf once, as `key`.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`Redirect`](_autosummary/cosmodol.routing.html.md#cosmodol.routing.Redirect)]


# _autosummary/cosmodol.stores.html.md

# cosmodol.stores

Mapping stores over a Cosmos DB container.

Two store flavors — pick one based on whether you have a fixed partition key value or
want to span the whole container:

- `CosmosItems` — fixed partition; keys are `id` strings; the simplest dict surface.
- `CosmosPartitionedItems` — whole container; keys are `(pk_value, id)` tuples.

See `misc/docs/architecture.md` Layer B and `misc/docs/design_decisions.md` §3.

### Classes

| [`CosmosItems`](_autosummary/cosmodol.stores.html.md#cosmodol.stores.CosmosItems)(container, \*, partition_key_value)   | `MutableMapping[str, dict]` over one fixed partition of a Cosmos container.   |
|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`CosmosPartitionedItems`](_autosummary/cosmodol.stores.html.md#cosmodol.stores.CosmosPartitionedItems)(container, \*[, ...])      | `MutableMapping[tuple[str, str], dict]` over all partitions of a container.   |

### *class* cosmodol.stores.CosmosItems(container, `*`, partition_key_value, partition_key_path=None, connection=None, inject_id=True, inject_partition_key=True, strict_keys=True, strip_system_fields=True, record_ru=None)

Bases: `KvPersister`

`MutableMapping[str, dict]` over one fixed partition of a Cosmos container.

Keys are item `id` strings; values are JSON-dict items. The store auto-injects
`id` and the partition-key property on writes.

* **Parameters:**
  * **container** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`ContainerProxy`, [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – An already-built `ContainerProxy` or a `(database, container)`
    tuple / `{"database": ..., "container": ...}` dict to resolve via
    `connection`.
  * **partition_key_value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – The single partition-key value this store is scoped to.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Path of the partition-key property in items (e.g. `"/_pk"`,
    `"/id"`). Read from the container if absent.
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – `CosmosConnection` (or anything `from_anything` accepts).
    Ignored if `container` is a `ContainerProxy`.
  * **inject_id** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, auto-inject `"id"` into bodies on writes.
  * **inject_partition_key** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, auto-inject the partition-key property into bodies.
  * **strict_keys** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Validate `id` chars + length on writes.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Strip `_etag/_ts/_rid/_self/_attachments` from returned items.
  * **record_ru** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`float`](https://docs.python.org/3/builtins/functions.html#float)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]]) – Optional callback `(op_name, ru) -> None` invoked after each
    metal-layer op. Useful for Prometheus / logging.

#### query(sql, `*`, parameters=None)

Run a SQL query scoped to this partition. Yields raw item dicts (no stripping).

SQL addresses the stored documents, so this speaks the leaf’s language on both
ends: ids in the results are Cosmos ids, and documents are as stored. Neither is
passed through any `dol` wrapper around this store.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### *class* cosmodol.stores.CosmosPartitionedItems(container, `*`, partition_key_path=None, connection=None, inject_id=True, inject_partition_key=True, strict_keys=True, strip_system_fields=True, record_ru=None, len_via_query=False, silent_full_scan=False)

Bases: `KvPersister`

`MutableMapping[tuple[str, str], dict]` over all partitions of a container.

Keys are `(partition_key_value, id)` tuples. Use `CosmosItems` instead if you
have a fixed partition.

Iteration is cross-partition; the first call emits a `UserWarning` (silence with
`silent_full_scan=True`). `__len__` is **not** implemented by default; opt-in via
`len_via_query=True`. See `misc/docs/design_decisions.md` §§4, 6.

* **Parameters:**
  * **container** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`ContainerProxy`, [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – As in `CosmosItems`.
  * **partition_key_path** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Path of the partition-key property in items. Read from the
    container if absent.
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – As in `CosmosItems`.
  * **inject_id** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **inject_partition_key** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **strict_keys** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **strip_system_fields** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – As in `CosmosItems`.
  * **record_ru** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`float`](https://docs.python.org/3/builtins/functions.html#float)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]]) – As in `CosmosItems`.
  * **len_via_query** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, `__len__` runs a (cross-partition) COUNT query.
  * **silent_full_scan** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, `__iter__` does not emit the cross-partition warning.

#### query(sql, `*`, parameters=None, partition_key=None, cross_partition=False)

Pass-through to `base.query`: raw Cosmos ids and documents, as for
`CosmosItems.query`; `partition_key` is a stored partition-key value.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]


# _autosummary/cosmodol.testing.html.md

# cosmodol.testing

Testing helpers for cosmodol — emulator fixture and a minimal in-memory fake.

The emulator-backed pieces require Docker. Unit tests can use `FakeContainerProxy`
for fast in-memory testing of the metal layer without any SDK / network.

### Functions

| [`cosmos_emulator`](_autosummary/cosmodol.testing.html.md#cosmodol.testing.cosmos_emulator)([container_name, wait])   | Context manager that ensures the Linux vNext emulator is running.             |
|--------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| `docker_available`()                                                                       |                                                                               |
| [`emulator_is_running`](_autosummary/cosmodol.testing.html.md#cosmodol.testing.emulator_is_running)()                     | Return True if the Cosmos emulator's HTTPS endpoint (port 8081) is reachable. |
| [`mk_emulator_connection`](_autosummary/cosmodol.testing.html.md#cosmodol.testing.mk_emulator_connection)()                  | Build a `CosmosConnection` pointing at the running emulator.                  |

### Classes

| [`FakeContainerProxy`](_autosummary/cosmodol.testing.html.md#cosmodol.testing.FakeContainerProxy)(\*[, container_id, ...])   | A dict-of-dicts-backed stand-in for `azure.cosmos.ContainerProxy`.   |
|------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|

### *class* cosmodol.testing.FakeContainerProxy(`*`, container_id='fake-container', partition_key_path='/id')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A dict-of-dicts-backed stand-in for `azure.cosmos.ContainerProxy`.

Supports the subset of methods that cosmodol.base / .stores call:
`read_item`, `upsert_item`, `replace_item`, `delete_item`, `query_items`,
`read` (container metadata). Storage is `{(pk_value, id): item_dict}`.

#### execute_item_batch(batch_operations, partition_key)

All-or-nothing batch: on any failure the container is restored and the error
re-raised. Supports `create`/`upsert`/`replace`/`read`/`delete`.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

#### query_items(query, `*`, parameters=None, partition_key=None, enable_cross_partition_query=False, max_item_count=None, \*\*\_kw)

Very small SQL emulator: supports COUNT(1) and projections of c.id / c.<pk>.

Sufficient for the queries cosmodol issues internally. Real SQL is out of scope.

* **Return type:**
  [`Iterator`](https://docs.python.org/3/library/typing.html#typing.Iterator)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### cosmodol.testing.cosmos_emulator(container_name=None, `*`, wait=60.0)

Context manager that ensures the Linux vNext emulator is running.

If the emulator is already up (port 8081 reachable), do nothing on enter/exit.
Otherwise start it via `docker run` and stop it on exit. Note the emulator takes
~30-60 seconds to become ready.

* **Parameters:**
  * **container_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Docker container name. Random by default.
  * **wait** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Max seconds to wait for the endpoint to come up.
* **Yields:**
  The emulator connection string.
* **Raises:**
  [**RuntimeError**](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) – if Docker is unavailable and the emulator is not already running.

### cosmodol.testing.emulator_is_running()

Return True if the Cosmos emulator’s HTTPS endpoint (port 8081) is reachable.

* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)

### cosmodol.testing.mk_emulator_connection()

Build a `CosmosConnection` pointing at the running emulator. Disables SSL
verification (the emulator uses a self-signed cert).

* **Return type:**
  [`CosmosConnection`](_autosummary/cosmodol.connection.html.md#cosmodol.connection.CosmosConnection)


# _autosummary/cosmodol.trees.html.md

# cosmodol.trees

Tree-shaped stores: mapping-of-databases and mapping-of-containers.

- `CosmosDatabase` — keys are container names; values are `ContainerProxy` (or a
  store-wrapped form via `store_factory`).
- `CosmosAccount` — keys are database names; values are `CosmosDatabase` instances.

Container/database creation is NOT via `__setitem__` — too parameter-rich; use
`cosmodol.add_container(db_store, ...)` / `cosmodol.add_database(account_store, ...)`
(free functions, so a `dol` key codec around the store is honoured). See
`misc/docs/design_decisions.md` §7.

### Classes

| [`CosmosAccount`](_autosummary/cosmodol.trees.html.md#cosmodol.trees.CosmosAccount)([connection, database_factory])   | Mapping of database name → `CosmosDatabase`.                          |
|--------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`CosmosDatabase`](_autosummary/cosmodol.trees.html.md#cosmodol.trees.CosmosDatabase)(database, \*[, connection, ...]) | Mapping of container name → `ContainerProxy` (or store-wrapped form). |

### *class* cosmodol.trees.CosmosAccount(connection=None, `*`, database_factory=None)

Bases: `KvReader`

Mapping of database name → `CosmosDatabase`.

`__setitem__` is disabled — use `cosmodol.add_database(account_store, name, ...)`.
`__delitem__` refuses non-empty databases; use
`cosmodol.delete_database(account_store, name, force=True)`.

### *class* cosmodol.trees.CosmosDatabase(database, `*`, connection=None, store_factory=None)

Bases: `KvReader`

Mapping of container name → `ContainerProxy` (or store-wrapped form).

`__setitem__` is disabled — use `cosmodol.add_container(db_store, name, ...)`.
`__delitem__` refuses non-empty containers; use
`cosmodol.delete_container(db_store, name, force=True)`.

* **Parameters:**
  * **database** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[`DatabaseProxy`, [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Either an existing `DatabaseProxy`, a database name string (resolved
    via `connection`), or `None` (use `connection.database_name`).
  * **connection** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – `CosmosConnection` (or anything `from_anything` accepts).
  * **store_factory** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – Optional callable `(ContainerProxy) -> Mapping` used to wrap
    the value returned by `__getitem__`. Defaults to passing the
    `ContainerProxy` through.


# ai-agents.html.md

# For AI agents

`cosmodol` ships artifacts for coding agents alongside its code. This page lists
them, says where each lives in the repository, and points at the
machine-readable copies of this documentation.

## Skills

Skills are folders holding a `SKILL.md` (the [Agent Skills](https://agentskills.io) format): a description that tells an agent when to use it and a body with the procedure. Install one into your agent with `gh skill` (any host: `--agent claude-code`, `copilot`, `cursor`, `codex`, `gemini`), or use the copy bundled in the wheel.

### `cosmodol`

Use when developing, reviewing, or extending the cosmodol package (Azure Cosmos DB NoSQL/Core API as dol Mapping interfaces). Triggers on edits under i/cosmodol/, on imports of `cosmodol`, when adding new Cosmos store variants, codecs, or credential paths, when reasoning about partition keys / RU costs / consistency levels, when writing tests against the Cosmos DB emulator, and when answering “how do I use Cosmos DB from Python the dol way”.

Source: [`.claude/skills/cosmodol`](https://github.com/i2mint/cosmodol/tree/HEAD/.claude/skills/cosmodol).

## Machine-readable documentation

This site publishes the same documentation in forms that fit an agent’s context window:

- [`llms.txt`](https://i2mint.github.io/cosmodol/llms.txt): an index of every page with a one-line description ([llms.txt](https://llmstxt.org) format)
- [`cosmodol.md`](https://i2mint.github.io/cosmodol/cosmodol.md): the whole documentation as one Markdown file
- `<page>.html.md`: a rendered Markdown twin of every page, advertised from each page’s `<head>` with `<link rel="alternate" type="text/markdown">`
- [`objects.inv`](https://i2mint.github.io/cosmodol/objects.inv): the Sphinx inventory: a symbol-to-URL index (`sphobjinv convert plain objects.inv -`)


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-29 19:51 UTC** from commit 5af3c45 on branch master, for **cosmodol 0.0.10** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 5af3c455945359e5e5a4a4afd049cf9773ae5dda |
| Branch              | master                                   |
| Tags at this commit | 0.0.10                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/cosmodol       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/cosmodol                                                               |
| Run          | 52600332693                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | f5789e7d1aab0455dcde2010d8860a730986a75d (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #823774                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.0.10, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/cosmodol && cd cosmodol
git checkout 5af3c455945359e5e5a4a4afd049cf9773ae5dda
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


