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
poetry run ruff check src/
poetry run ruff format src/
```
### Test
```bash
poetry run pytest
```


## Future work
- Pitstop analysis
- Sprint race comparison
- Wet race performance analysis