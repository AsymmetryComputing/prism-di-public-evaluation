# Sanitized benchmark inputs

`universe_manifest.csv` lists the 665-ticker United States large-capitalization
universe used to build every benchmark instance in this evaluation, with the
survivorship-conditioning disclosure from the paper (Section 4.3): the
universe is restricted to names continuously listed 2015-2024, so it
excludes any name delisted during that period. Daily adjusted closing prices
were sourced from the public yfinance API and are not redistributed here;
recipients should re-fetch prices independently and are responsible for
their own terms-of-use compliance with the data provider.

No client data, account holdings, or engine state are contained in this
repository.
