# TCMB Deposit Rate Analysis

A small Python project that tracks weekly Turkish lira deposit rates for maturities up to three months. The dataset contains eight observations from 16 October to 4 December 2026.

## Result

The largest week-over-week move was **+1.14 percentage points**, from **42.59%** on 27 November to **43.73%** on 4 December 2026. The analysis ranks changes by absolute size but reports the signed change. It only compares consecutive calendar weeks with observations in both weeks.

![Weekly line chart of TCMB deposit rates from 16 October to 4 December 2026](faiz-grafigi.png)

## Run locally

From the project folder, run these commands with Python 3.14 (tested with Matplotlib 3.11.0):

```bash
python3 -m pip install matplotlib==3.11.0
python3 analiz.py
python3 grafik.py
```

- `faizler.csv`: observation date and annualized rate (%).
- `analiz.py`: prints the weekly changes and the largest move. No third-party package required.
- `grafik.py`: plots the rates and saves `faiz-grafigi.png`.

## Data source

[Central Bank of the Republic of Türkiye (TCMB), EVDS series TP.TRY.MT02](https://evds3.tcmb.gov.tr/tumSeriler/450501/bie_mt100h/TP.TRY.MT02). The series is an annualized, weighted market average, not an individual bank quote.
