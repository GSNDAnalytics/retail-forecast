# Monthly retail forecasting

Run `python3 evaluate.py monthly.csv` with a two-column CSV (ISO date, sales) containing consecutive monthly observations. Compare last year's same-month sales with a seasonal estimate adjusted by the historical mean year-over-year change. Each prediction uses only observations available before its forecast month. MAE is in the input series' units. An aggregate sales series illustrates planning performance; reorder quantities require SKU-level demand and lead times.
