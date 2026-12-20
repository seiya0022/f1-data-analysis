# f1-data-analysis
project for data analysis, getting data from jolpica-f1 api and visualise

### 1. Qualify team mate analysis

### 2. Race result analysis

### 3. xxxx

## get f1 data from jolpica-f1 API



## Development
### Setup
```bash
poetry install
```

### Run
```bash
poetry run python -m f1_data_analysis.api_client
poetry run python -m f1_data_analysis.parsing
```

### Lint / Format
```bash
poetry run ruff check src/ # check .py files under src/ directory
poetry run ruff check # check all the .py files under current directory
poetry run ruff format src/ # format .py files under src/ directory
poetry run ruff format # format all the .py files under current directory
```
### Test
```bash
poetry run pytest -v
```

## Future feature to develop
[ ] catching: once obtain data from api, cache the data and don't have to call the API repeatedly.
[ ] introduce original error type to provide more precise and understandable error messages.
[ ] transform time information into numeric.
[ ] Introduce `pytest.raise(ValueError, match=...)` and devide format errors and range errors. 

## Future work I want to analyze from the F1-api data
- Pitstop analysis
- Sprint race comparison
- Wet race performance analysis
