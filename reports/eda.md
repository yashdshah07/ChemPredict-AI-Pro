# Training history

Revised observations for description only. See artifacts/history.html. No feature or model decisions based on held-out observations.

Level lag-one correlation 0.960 vs 0.554 for changes. Persistence can inflate relationships in levels. Annual volatility differences suggest instability. Neither diagnostic establishes stationarity, a structural break or causation. Small seasonal cells are noisy.

## Coverage and missing counts

|              |   available |   missing |
|:-------------|------------:|----------:|
| WPU0614      |          97 |         0 |
| DCOILBRENTEU |          97 |         0 |
| DCOILWTICO   |          92 |         5 |
| DEXINUS      |          97 |         0 |
| DHHNGSP      |          97 |         0 |
| GPR          |          97 |         0 |

## Monthly changes (%)

|              |   count |   mean |    std |     min |    25% |    50% |    75% |    max |
|:-------------|--------:|-------:|-------:|--------:|-------:|-------:|-------:|-------:|
| WPU0614      |      96 | -0.122 |  3.854 | -14.734 | -1.611 |  0.305 |  1.988 |  7.68  |
| DCOILBRENTEU |      96 | -0.689 |  9.229 | -26.724 | -4.81  |  0.376 |  5.4   | 21.642 |
| DCOILWTICO   |      89 | -0.375 |  9.444 | -28.246 | -5.314 |  0.936 |  5.178 | 23.535 |
| DEXINUS      |      96 |  0.586 |  2.169 |  -3.569 | -0.813 |  0.476 |  1.606 |  6.777 |
| DHHNGSP      |      96 | -0.649 | 11.771 | -25.539 | -8.646 | -3.36  |  6.741 | 45.993 |
| GPR          |      96 |  1.995 | 18.895 | -36.407 | -9.398 | -0.904 | 11.201 | 73.67  |

## PPI by year, including partial years

|      |   level |   change |   volatility |
|-----:|--------:|---------:|-------------:|
| 2008 | 277.808 |   -2.048 |      nan     |
| 2009 | 225.658 |    2.029 |        6.77  |
| 2010 | 273.967 |    1.016 |        2.285 |
| 2011 | 331.6   |    0.519 |        2.624 |
| 2012 | 309.6   |   -0.112 |        3.355 |
| 2013 | 306.133 |   -0.055 |        2.578 |
| 2014 | 293.508 |   -0.982 |        1.755 |
| 2015 | 237.475 |   -1.259 |        3.513 |
| 2016 | 217.4   |   -2.99  |        1.961 |

## Calendar month changes (%)

|    |   count |   mean |   std |
|---:|--------:|-------:|------:|
|  1 |       8 |  0.224 | 4.857 |
|  2 |       8 |  2.442 | 1.971 |
|  3 |       8 |  0.831 | 2.574 |
|  4 |       8 |  1.192 | 2.37  |
|  5 |       8 |  0.678 | 2.756 |
|  6 |       8 | -0.092 | 4.256 |
|  7 |       8 |  0.731 | 3.276 |
|  8 |       8 | -0.086 | 2.733 |
|  9 |       8 | -0.222 | 2     |
| 10 |       8 | -2.655 | 5.269 |
| 11 |       8 | -2.159 | 4.722 |
| 12 |       8 | -2.343 | 5.823 |

## Change correlations

|              |   WPU0614 |   DCOILBRENTEU |   DCOILWTICO |   DEXINUS |   DHHNGSP |    GPR |
|:-------------|----------:|---------------:|-------------:|----------:|----------:|-------:|
| WPU0614      |     1     |          0.714 |        0.624 |    -0.252 |     0.159 | -0.036 |
| DCOILBRENTEU |     0.714 |          1     |        0.916 |    -0.309 |     0.134 | -0.049 |
| DCOILWTICO   |     0.624 |          0.916 |        1     |    -0.23  |     0.121 |  0.053 |
| DEXINUS      |    -0.252 |         -0.309 |       -0.23  |     1     |    -0.037 | -0.07  |
| DHHNGSP      |     0.159 |          0.134 |        0.121 |    -0.037 |     1     | -0.107 |
| GPR          |    -0.036 |         -0.049 |        0.053 |    -0.07  |    -0.107 |  1     |

## Correlation with PPI change by indicator lag in months

|              |      0 |      1 |      2 |      3 |      4 |      5 |      6 |
|:-------------|-------:|-------:|-------:|-------:|-------:|-------:|-------:|
| WPU0614      |  1     |  0.554 |  0.307 | -0.043 | -0.086 | -0.209 | -0.207 |
| DCOILBRENTEU |  0.714 |  0.658 |  0.47  |  0.197 |  0.085 | -0.032 | -0.118 |
| DCOILWTICO   |  0.624 |  0.602 |  0.456 |  0.194 |  0.083 | -0.014 | -0.137 |
| DEXINUS      | -0.252 | -0.459 | -0.326 | -0.161 | -0.011 | -0.009 | -0.08  |
| DHHNGSP      |  0.159 |  0.119 |  0.259 |  0.254 |  0.128 | -0.084 | -0.235 |
| GPR          | -0.036 |  0.116 |  0.047 |  0.053 | -0.036 | -0.016 | -0.116 |
