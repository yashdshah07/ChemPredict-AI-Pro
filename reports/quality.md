# Latest snapshot quality

| Series       | First      | Last       |   Raw rows |   Nulls |   Excluded months since 2008 | Units          |
|:-------------|:-----------|:-----------|-----------:|--------:|-----------------------------:|:---------------|
| WPU0614      | 1973-12-01 | 2026-11-01 |        636 |       0 |                            0 | Index 1982=100 |
| DCOILBRENTEU | 1987-05-20 | 2026-12-08 |      10320 |    1173 |                            0 | USD/bbl        |
| DCOILWTICO   | 1986-01-02 | 2026-12-08 |      10679 |    1118 |                            5 | USD/bbl        |
| DEXINUS      | 1973-01-02 | 2026-12-11 |      14074 |     554 |                            0 | INR/USD        |
| DHHNGSP      | 1997-01-07 | 2026-12-08 |       7805 |    2059 |                            0 | USD/MMBtu      |
| GPR          | 1985-01-01 | 2026-11-01 |        503 |       0 |                            0 | Index          |

Rows include vendor calendar blanks. Recent GPR begins in 1985. The market table stops at November 2026 to exclude partial December. Daily series require 15 observations per calendar month. No interpolation. Sparse months since January 2008 follow.

|                     |   WPU0614 |   DCOILBRENTEU |   DCOILWTICO |   DEXINUS |   DHHNGSP |   GPR |
|:--------------------|----------:|---------------:|-------------:|----------:|----------:|------:|
| 2011-04-01 00:00:00 |         0 |              0 |            1 |         0 |         0 |     0 |
| 2011-05-01 00:00:00 |         0 |              0 |            1 |         0 |         0 |     0 |
| 2011-06-01 00:00:00 |         0 |              0 |            1 |         0 |         0 |     0 |
| 2011-07-01 00:00:00 |         0 |              0 |            1 |         0 |         0 |     0 |
| 2015-01-01 00:00:00 |         0 |              0 |            1 |         0 |         0 |     0 |

## Forecast design

| series       |   size |   proxy rows |
|:-------------|-------:|-------------:|
| DCOILBRENTEU |    225 |           93 |
| DCOILWTICO   |    225 |           93 |
| DEXINUS      |    225 |           93 |
| DHHNGSP      |    225 |           93 |
| GPR          |    225 |          163 |
| WPU0614      |    225 |           93 |

Delayed PPI origins

| issue      | observation   | available_by   |
|:-----------|:--------------|:---------------|
| 2025-10-31 | 2025-08-01    | 2025-10-31     |
| 2025-11-30 | 2025-09-01    | 2025-11-30     |
| 2025-12-31 | 2025-09-01    | 2025-12-31     |

Missing feature counts before fold-local median replacement

|                 |   missing |
|:----------------|----------:|
| issue           |         0 |
| last            |         0 |
| prior           |         0 |
| mean6           |         0 |
| sd6             |         0 |
| mom1            |         0 |
| mom3            |         0 |
| seasonal        |         0 |
| sin             |         0 |
| cos             |         0 |
| DCOILBRENTEU_1m |         0 |
| DCOILBRENTEU_3m |         0 |
| DCOILWTICO_1m   |         0 |
| DCOILWTICO_3m   |         0 |
| DEXINUS_1m      |         0 |
| DEXINUS_3m      |         0 |
| DHHNGSP_1m      |         0 |
| DHHNGSP_3m      |         0 |
| GPR_1m          |         0 |
| GPR_3m          |         0 |
