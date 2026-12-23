# f1-data-analysis
project for data analysis, getting data from jolpica-f1 api and visualise

### 1. Qualify team mate analysis
#### Compare positions between team mates
User will provide list of constructor(s) to compare team mates in the constructor(s).
Although user supposed to provide only one constructor name, multiple constructors name can be also
provided by users and plot the drivers positions together.

#### Compare time difference
When it comes to compare time difference between team mates, I decided to compare
time on the last session that both drivers attended. This is because we can compare 
the pure difference of the drivers without the effect of surcuit conditions, weather and so on.
Also the final position of the qualifying is compared between the team mates.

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
- [ ] catching: once obtain data from api, cache the data and don't have to call the API repeatedly.
- [ ] introduce original error type to provide more precise and understandable error messages.
- [x] Transform time information into numeric.
- [x] Enable multiple constructors qualifying results comparison.
- [ ] Race results comparison.
- [ ] Introduce `pytest.raise(ValueError, match=...)` and devide format errors and range errors.
- [ ] Switch plotly to generate figures to make the products more interactive and appealing. 

## Future work I want to analyze from the F1-api data
- Pitstop analysis
- Sprint race comparison
- Wet race performance analysis
