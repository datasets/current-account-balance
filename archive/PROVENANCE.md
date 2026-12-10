# Provenance: current-account balances by economy

Frozen snapshot retrieved 10 December 2026 from the World Bank World Development Indicators API. Both observation responses report source 2 and last-updated date 11 November 2026. Retrieval requests cover 1960–2025; coverage differs by economy and measure. The original JSON responses, indicator definitions and economy catalogue are archived with URLs, byte sizes and SHA-256 digests in manifest.json. Each observation response contains all 17,556 records on one page, including nulls and aggregates.

## Producer, publisher and definitions

Current-account balance in current US dollars (`BN.CAB.XOKA.CD`) is sourced by WDI from the IMF Balance of Payments Statistics Yearbook and data files. The GDP-share indicator (`BN.CAB.XOKA.GD.ZS`) also credits World Bank WDI and OECD national accounts. The World Bank is the authoritative distributor of this captured WDI vintage; this package does not independently reconstruct national balance-of-payments accounts or recalculate the GDP denominator.

The archived indicator metadata defines current transactions as goods and services, earned income and transfer income between residents and non-residents. Values use the resident economy's perspective: positive is a surplus and negative is a deficit. This is broader than trade in goods and services and is not a bilateral trade balance. Current-dollar amounts are nominal and not inflation adjusted. The similarly named current external balance in national accounts can use the opposite perspective and sign; this package uses only the two identified BoP indicators.

## Selection and missingness

Economies are identified using the captured country catalogue. Entries with region identifier `NA` are World Bank aggregates and are excluded from the economy-level output. Preserve the World Bank economy codes and names rather than implying that all reporting economies are sovereign states or that every identifier is an ISO standard. An economy-year is retained if either measure is non-null; a missing counterpart remains blank. Null source observations are not zeroes, and wholly missing years are not interpolated. The GDP-share series is provided by WDI, not derived from the dollar series by DataHub.

Selected-economy charts illustrate their individual histories. They do not form a world balance, a bilateral comparison, a causal account or an investment forecast. Regional aggregates overlap and must not be added to countries; none are included in the published economy rows. Historical estimates and methods can change across WDI vintages.

## Licence and capture evidence

Both official indicator pages explicitly display `CC BY-4.0`: https://data.worldbank.org/indicator/BN.CAB.XOKA.GD.ZS and https://data.worldbank.org/indicator/BN.CAB.XOKA.CD . These pages were read with the web browser tool on 10 December 2026. Direct HTML downloads returned HTTP 403, so no HTML copy is claimed in this archive. The five successful API JSON responses are complete and independently hash-checked. The source lineage remains IMF, World Bank and OECD as specified above; the licence is the World Bank's explicit label for these distributed indicators, not a blanket claim about every IMF product.

Package licence: CC BY 4.0, with producer and distributor attribution. Scope and licence decision are recorded in factory-but.12.4.156 (review-after). Upkeep is frozen, with no scheduled refresh. A new snapshot requires source capture, metadata/coverage review, rebuild, independent checking and the data gate before publication. Requests used a DataHub organisational user agent, with no personal user identity. No social posting accompanies this package.
