# Inventory Service (legacy demo)

A small but realistic inventory/ordering library written for **Python 3.7**. It is the demo
target for the migration harness: on Python 3.12 its own test suite fails, because it still uses
APIs that were removed from the standard library.

| Removed API used here | Removed in |
|---|---|
| `from collections import Mapping, MutableMapping, Sequence, Iterable, Callable, ...` | 3.10 |
| `collections.MutableMapping`, `collections.Mapping`, ... (attribute access) | 3.10 |
| `inspect.getargspec` | 3.11 |
| `unittest` aliases `assertEquals`, `assertNotEquals`, `assertRegexpMatches`, `assertRaisesRegexp`, `assertAlmostEquals`, `failUnless`, `assert_` | 3.12 |

Deprecated (still working, reported as findings): `asyncio.get_event_loop()` outside a running
loop, `datetime.utcnow()`.

Version pins that also need to move: `pyproject.toml` (`requires-python`, ruff `target-version`),
`setup.cfg` (`python_requires`), `.python-version`, `.github/workflows/ci.yml`, `Dockerfile`.

## Run the tests

```bash
python -m unittest discover -v
```

On Python 3.12 this fails before the migration and passes after it.

## Migrate it with the harness

```bash
harness migrate "Migrate this repository to Python 3.12" --repo <this repo> --pack python --yes
```
