# Optimizing Vehicle Scrapping Schedule Using Dynamic Programming

Python implementation of a vehicle replacement/scrapping decision model using Dynamic Programming.

## Objective
Find an economically preferred replacement year by balancing vehicle depreciation, fuel cost, annual usage and resale value.

## Method
1. Estimate annual depreciation and fuel cost.
2. Calculate cumulative cost for keeping a vehicle for each age.
3. Use Dynamic Programming to compare replacement decisions over a finite horizon.
4. Recover the optimal replacement schedule.
5. Compare it with a keep-until-end baseline.
6. Plot cost components by vehicle age.

## Run
```bash
pip install -r requirements.txt
python -m src.main
```

The sample dataset is illustrative. The original CV percentages (15% depreciation reduction and 20% higher returns) are not claimed here because the original project dataset/assumptions were not provided.

## Technologies
Python | Dynamic Programming | Optimization | Cost Modelling | NumPy | Pandas | Matplotlib | Pytest
