How much is the energy price cap, and how has it changed since it began? This dataset gives the levels of Ofgem's default tariff cap, the most a supplier can charge households in Great Britain on a standard variable tariff, for every cap period from April 2017 to March 2027: for electricity, gas and dual fuel, by payment method, at typical use and at nil use (the standing charge alone).

## What stands out

- **The cap rises 26% in January 2027.** For a typical dual-fuel household paying by direct debit Ofgem has set it at £2,166 a year for January-March 2027, up from £1,723, the highest since April-June 2023 (the model levels in this dataset, before levelisation, are £2,158 and £1,715). Gas rises by a third and electricity by nearly a fifth.
- **The 2022-23 crisis peak was three times the level before it.** At today's typical use the cap reached £3,582 in January-March 2023, against £1,093 in winter 2021-22. Government support (the Energy Price Guarantee, October 2022 to June 2023) kept what households actually paid below the cap.
- **Standing charges have doubled.** The cap at zero use, the standing charges for gas and electricity together, rose from £154 a year in 2017 to £299 in January 2027.

## Data

- `data/price-cap.csv`: one row per payment method, fuel, consumption level and cap period, with the cap in pounds a year including VAT, averaged across Great Britain's regions, at two consumption levels: today's typical use, for comparing periods, and the benchmark use Ofgem applied at the time.

Cap periods were six months long until September 2022 and three months since.

## Method and caveats

The cap limits the unit rates and standing charges suppliers can charge; it is not a cap on bills, so a household using more pays more. These are the levels in Ofgem's cap model. Since April 2024 Ofgem has added a final step, levelisation, which moves some costs from prepayment to direct debit customers; the model sheets leave it out, so from April 2024 the direct debit figures here are a few pounds below the caps Ofgem announced (£2,158 against £2,166 for January-March 2027) and the prepayment figures about 3% above them (£2,161 against £2,108). Use Ofgem's announcements for the exact current cap, and this dataset for the history. `cap_at_current_typical_use` restates every period at today's typical use (2,500 kWh of electricity and 9,500 kWh of gas a year since July 2026), as Ofgem's model does, so periods compare like for like. `cap_at_benchmark_use_then` uses the licence benchmark of the time (3,100 and 12,000 kWh until December 2025). Ofgem's announcements used the same until September 2020, then a lower typical use (2,900 and 12,000 kWh from October 2020, 2,700 and 11,500 from October 2023) until the benchmark caught up in 2026; so this column matches the announced caps in 2019-20 and from January 2026 (apart from levelisation), but not in between. The caps from October 2026 include the government's cut of VAT on electricity to 0%, which runs to the end of June 2027. Figures for periods before the cap began in January 2019 are Ofgem's estimates of what the cap would have been. Regional caps differ from these GB averages.

## Source and licence

Ofgem, [energy price cap model](https://www.ofgem.gov.uk/sites/default/files/2026-11/default-tariff-cap-level.xlsx) (default tariff cap level, v1.32, 25 November 2026), sheets "1b Historical level tables" and "1c Consumption adjusted levels", and Ofgem's [letter of 25 November 2026](https://www.ofgem.gov.uk/sites/default/files/2026-11/summary-of-changes-to-energy-price-cap-1-January-to-31-March-2027.pdf) for the announced January-March 2027 caps, retrieved 19 December 2026 and archived in `archive/`. Ofgem's [copyright page](https://www.ofgem.gov.uk/copyright): "You may use Crown copyright information (not including logos) free of charge in any format or medium, under the terms of the Open Government Licence." Contains public sector information licensed under the Open Government Licence v3.0.

## Upkeep

Frozen snapshot of 19 December 2026 (cap model of 25 November 2026, to March 2027). Ofgem publishes a new model each quarter under a new address; `scripts/fetch.sh <url>` downloads it and `scripts/build.py` (Python with openpyxl) rebuilds the CSV.
