# Provenance

All files retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`.

| File | URL | sha256 |
|---|---|---|
| birth_sex_ethnic.csv | https://storage.dosm.gov.my/demography/birth_sex_ethnic.csv | c241b16b6ea6fa49c4f544e4ef1dad2e4c8a2f7291f13ba3afcb70737b9cbef8 |
| births.csv | https://storage.data.gov.my/demography/births.csv | 1f650cc79b97cf4503febbffa50d91f65411f6a585aa3a094edb64c96959c612 |

The API (https://api.data.gov.my/data-catalogue?id=births_annual_sex_ethnic&limit=5000) gives the same 546 rows and values as the yearly file.

## Terms

Both dataset pages (https://data.gov.my/data-catalogue/births_annual_sex_ethnic and https://data.gov.my/data-catalogue/births): "This data is made open under the Creative Commons Attribution 4.0 International License (CC BY 4.0). A copy of the license is available Here." robots.txt of data.gov.my, open.dosm.gov.my and www.dosm.gov.my allows everything; the storage hosts have none. No consent pop-up.

## What the sources say

Yearly table (data as of 2025, updated 15 October 2026, next update 31 October 2027): "derived based on births registered with JPN. Accordingly, if a birth is not registered with JPN (for instance, if a foreigner chooses to register their child in their home country, or if a resident in a remote area does not register the birth of their child), it will not count in this dataset. Figures for 2010-2019 will be revised in future updates."

Daily file (data as of 31 July 2023, no next update): "this date represents the actual date of birth and NOT the date of registration with JPN"; "Data for past dates may be revised in future updates; this represents people registering children outside a 1 month window from their date of birth."

JPN is the National Registration Department. The groups are Malay, other Bumiputera, Chinese, Indian, other citizens and non-citizen residents. The last two have been blank since 2023, but are still in the total: the named groups fall 27,000 to 28,000 births a year short of it.

## Cross-checks

- The Department of Statistics' release Vital Statistics, Malaysia, 2025 (https://www.dosm.gov.my/portal-main/release-content/vital-statistics-malaysia-2025) gives Chinese births of 44,818 in 2023 and 44,914 in 2024, Malay 305,494 and 272,718, and Indian 20,064 and 17,914: the same as the yearly table. Press reports in 2025 gave lower Chinese figures for 2024, apparently from early quarterly counts.
- The 2026 release gives 396,175 births in 2025, 8.6% of them Chinese: the same as the table.
- The 2014 release gave 511,865 births for 2014 as "preliminary which does not include late registration"; the table now has 528,612.
- No official Malaysian statement of a reason for the Dragon-year pattern was found, so none is given.

## Changes made

Groups and sexes relabelled in plain words; date cut to the year. No birth figure is altered. The usual number of births in same-number-dates.csv, and every percentage, is calculated by us.
