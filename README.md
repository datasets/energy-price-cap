How much is the energy price cap, and how has it changed since it began? This dataset gives Ofgem's default tariff cap, the most a supplier can charge households in Great Britain on a standard variable tariff, for every cap period from April 2017 to March 2027: for electricity, gas and dual fuel, by payment method, at typical use and at nil use (the standing charge alone).

## What stands out

- **The cap rises 26% in January 2027.** For a typical dual-fuel household paying by direct debit it goes from £1,715 a year in October-December 2026 to £2,158 in January-March 2027, the highest since April-June 2023. Gas rises by a third (from £860 to £1,144), electricity by a fifth (from £855 to £1,014).
- **The 2022-23 crisis peak was three times the level before it.** At today's typical use the cap reached £3,582 in January-March 2023, against £1,093 in winter 2021-22. Government support (the Energy Price Guarantee) capped what households actually paid below the cap in that winter.
- **Standing charges have doubled.** The cap at zero use, the standing charges for gas and electricity together, rose from £154 a year in 2017 to £299 in January 2027.

## Data

- `data/price-cap.csv`: one row per payment method, fuel, consumption level and cap period, with the cap in pounds a year including VAT, averaged across Great Britain's regions, at two consumption levels: today's typical use, for comparing periods, and the benchmark use Ofgem applied at the time.

Cap periods were six months long until September 2022 and three months since.

## Method and caveats

The cap limits the unit rates and standing charges suppliers can charge; it is not a cap on bills, so a household using more pays more. Ofgem's typical use was lowered in 2026, to 2,700 kWh of electricity and 11,500 kWh of gas a year from January and 2,500 and 9,500 from July (it had been 3,100 and 12,000), so figures at the benchmark use of the time fall in 2026 partly because the benchmark fell; `cap_at_current_typical_use` restates every period at today's use, as Ofgem's model does. The cap from October 2026 to March 2027 includes the government's cut of VAT on electricity to 0%. Figures for periods before the cap began in January 2019 are Ofgem's estimates of what the cap would have been. Regional caps differ from these GB averages.

## Source and licence

Ofgem, [energy price cap model](https://www.ofgem.gov.uk/sites/default/files/2026-11/default-tariff-cap-level.xlsx) (default tariff cap level, v1.32, 25 November 2026), sheets "1b Historical level tables" and "1c Consumption adjusted levels", retrieved 19 December 2026 and archived in `archive/`. Ofgem's [copyright page](https://www.ofgem.gov.uk/copyright): "You may use Crown copyright information (not including logos) free of charge in any format or medium, under the terms of the Open Government Licence." Contains public sector information licensed under the Open Government Licence v3.0.

## Upkeep

Frozen snapshot of 19 December 2026 (cap model of 25 November 2026, to March 2027). Ofgem publishes a new model each quarter under a new address; `scripts/fetch.sh <url>` downloads it and `scripts/build.py` (Python with openpyxl) rebuilds the CSV.
