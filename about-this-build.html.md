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
