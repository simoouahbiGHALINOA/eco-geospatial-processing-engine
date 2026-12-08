# eco-geospatial-processing-engine

A validated geographic point and great-circle distance utility.

## What this project does

A dependency-free Python starter for validating latitude/longitude coordinates and computing great-circle distance. It is a small foundation, not a routing or GIS platform.

## What you will find

- A small, typed domain library implementing the core behavior.
- A runnable command-line example with no external service dependency.
- Focused tests for the supported behavior and important invalid inputs.
- CI checks and short design/development notes.

## Requirements

- Python 3.11 or newer; development checks use Ruff.

## Run the example

```powershell
python -m pip install -e '.[dev]'
python -m eco_geospatial_processing_engine
```

## Validate changes

```powershell
ruff check .
python -m unittest discover -s tests -v
python -m pip wheel --no-deps --no-build-isolation . -w dist
```

## Boundaries

This repository is a working starter, not a production-ready platform. The README and [architecture notes](docs/architecture.md) describe what is intentionally out of scope. No license is granted by this repository unless one is added separately.

## Documentation

- [Architecture](docs/architecture.md)
- [Development](docs/development.md)
