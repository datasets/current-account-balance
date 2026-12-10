Annual current account balances for 200 World Bank economies, in current US dollars and as a percentage of GDP. The dataset contains 7,842 economy-year observations spanning 1960–2025; coverage differs by economy. Regional and income-group aggregates are excluded.

## What stands out

In 2025, the US current account deficit was about $1.2 trillion, or 3.8% of GDP. China's surplus was about $740 billion, also about 3.8% of GDP. Each measures transactions with the rest of the world; these are not bilateral balances between the US and China.

## Data and interpretation

- [Annual balances CSV](https://datahub.io/core/current-account-balance/_r/-/data/annual.csv): economy code, year, current account balance as a percentage of GDP and balance in current US dollars.
- [Economy metadata CSV](https://datahub.io/core/current-account-balance/_r/-/data/economies.csv): names, World Bank region and income classifications, and each economy's observed coverage.

The **current account is broader than the trade balance**. It covers transactions in goods and services, primary income such as investment and labour income, and secondary income such as transfers between residents and non-residents. Positive values denote a surplus from the resident economy's perspective; negative values denote a deficit.

`percent_gdp` uses GDP to scale the current account balance. `current_usd` is expressed in nominal US dollars and is not adjusted for inflation. These are the two separately published World Bank indicators; this package does not reconstruct one from the other or import a third GDP series.

Missing does not mean zero. We retain an economy-year whenever either measure is present and leave the other field empty. This snapshot has 69 observations with a dollar balance but no percentage-of-GDP value; none of its retained rows lacks a dollar value. Years with neither measure are omitted. No values are interpolated, and source numeric precision is retained rather than rounded to the API's display-decimal hint.

The World Bank catalogue includes countries and other economies; the codes do not assert sovereign status. Its region and income classifications are those of this snapshot, not historical classifications for each observation year. The charts show selected economies, not an exhaustive world balance; summing them should not be expected to produce zero.

## Source and licence

Publisher: World Bank, *World Development Indicators*, [Current account balance (% of GDP), BN.CAB.XOKA.GD.ZS](https://data.worldbank.org/indicator/BN.CAB.XOKA.GD.ZS) and [Current account balance (BoP, current US$), BN.CAB.XOKA.CD](https://data.worldbank.org/indicator/BN.CAB.XOKA.CD). Both indicator pages state [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please attribute the World Bank and the original producers when reusing the data.

The indicator metadata attributes balance-of-payments data to the International Monetary Fund's *Balance of Payments Statistics Yearbook* and data files. The percentage-of-GDP indicator additionally cites World Bank WDI and OECD national accounts data. DataHub joined the indicators, excluded aggregates and added the coverage metadata; the World Bank and original producers do not endorse this adaptation.

This is a **frozen snapshot** retrieved on December 10, 2026. Both indicator API responses report a source update date of November 11, 2026; the requested years are 1960–2025. The package is not updated automatically and source estimates may later be revised. Raw API responses, URL and checksum evidence, indicator definitions and licence provenance are retained in the [GitHub repository](https://github.com/datasets/current-account-balance).

## Method and reproduction

The build joins each indicator record to the World Bank economy catalogue by its two-character identifier, checking the economy name and three-character code where applicable. Catalogue entries with `region.id = NA` are aggregates and are excluded by that classification, not by guessing from names. Only economies with at least one retained observation enter the metadata file.

The indicator join is one-to-one on economy and year. Each complete source response contains 17,556 records, one per year for 266 source entities across 1960–2025, including null values and aggregates. API page counts, totals, matching key sets, common source versions and unique keys are checked before filtering. Every retained row comes from at least one reported value.

Use Python 3 for the dependency-free offline build and Node.js for the publication checks:

```sh
python3 build.py
node scripts/validate-datapackage.mjs .
node scripts/dataset-check.mjs . --new
```

The build verifies source hashes, separately pinned indicator checksums, indicator identities, pagination, catalogue joins, missing-value counts and literal source anchors. JSON decimals are read with Python's decimal arithmetic so the CSV preserves the source's precision. A future snapshot requires explicit capture and renewed checks of coverage, definitions, provenance and headline facts before publication.
