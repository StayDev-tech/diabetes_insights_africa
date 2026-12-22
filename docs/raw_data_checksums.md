# Raw Data Checksums

**Project:** Diabetes Insights Africa
**Date computed:** 2026-12-18
**Algorithm:** SHA-256

These hashes identify the exact versions of the raw NCD-RisC files in `data/raw/`. The ZIP file is hashed as a whole file, not its contents.

The raw data is not tracked by Git, so use these hashes to confirm that the local files have not changed and match the versions used in the analysis.

| File | Size (bytes) | SHA-256 |
|---|---|---|
| `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip` | 8,827,664 | `f4a85eb82e7be2d8e3720187cd0a082677f2d3e5b2385b91f8577f83ad5b1d97` |
| `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv` | 2,099,720 | `08b48df3cc1fe2c74847cc329790909bbfbdeb0756e228ca3df6147950dc8e25` |
| `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv` | 1,956,088 | `7fcfe4bd3d1d64566d318707738aafbcc9aa0f40d2b1ddc62270b12fbc2bc0dd` |

## How to verify

From the project root, compute the hashes and compare them with the table above.

Git Bash, macOS or Linux:

```bash
sha256sum data/raw/*
```

PowerShell:

```powershell
Get-FileHash data\raw\* -Algorithm SHA256
```

PowerShell prints the hashes in uppercase; the comparison is not case-sensitive.
