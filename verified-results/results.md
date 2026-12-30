# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:44:38.638235+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52761727431
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98dff16edcecf0c11d0aca31515b83bec66b2f06 (atomic ledger/results publication)
**Ledger generation:** 5946 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 953.74 | 97.174 | 98.112 | +10.28% | +0.26% | 0.78x | 3.8 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4415 | 95.408 | 99.590 | +7.11% | -0.16% | 0.66x | 0.8 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04318 | 93.958 | 93.338 | +5.81% | +0.81% | 0.65x | 4.6 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003533 | 86.954 | 89.504 | +7.81% | -0.31% | 0.90x | 11.3 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1255 | 82.232 | 79.684 | +7.45% | -0.08% | 1.29x | 8.0 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1575.46 | 68.932 | 72.862 | +2.56% | +0.08% | 0.57x | 0.1 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.6854 | 68.289 | 74.791 | +3.82% | +0.11% | 0.30x | 6.0 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | VVV/USD | 36.513 | 68.099 | 68.304 | +2.41% | +0.34% | 0.81x | 7.1 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.11691 | 65.208 | 71.722 | +2.88% | -0.45% | 0.57x | 6.8 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 60.26 | 64.922 | 65.502 | +1.62% | +0.08% | 0.90x | 1.7 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.37 | 63.107 | 60.610 | +0.91% | -0.09% | 1.30x | 1.5 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75394 | 58.163 | 58.968 | +0.58% | +0.17% | 0.83x | 0.1 | 2026-12-30T13:44:32.220661+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.590 | 2.4415 | -0.16% | 0.66x |
| 2 | ZEC/USD | 98.112 | 953.74 | +0.26% | 0.78x |
| 3 | NIGHT/USD | 93.338 | 0.04318 | +0.81% | 0.65x |
| 4 | PENGU/USD | 89.504 | 0.003533 | -0.31% | 0.90x |
| 5 | ENA/USD | 79.684 | 0.1255 | -0.08% | 1.29x |
| 6 | UNI/USD | 74.791 | 4.6854 | +0.11% | 0.30x |
| 7 | ETH/USD | 72.862 | 1575.46 | +0.08% | 0.57x |
| 8 | ALGO/USD | 71.722 | 0.11691 | -0.45% | 0.57x |
| 9 | VVV/USD | 68.304 | 36.513 | +0.34% | 0.81x |
| 10 | SOL/USD | 65.502 | 60.26 | +0.08% | 0.90x |
| 11 | HYPE/USD | 60.610 | 65.37 | -0.09% | 1.30x |
| 12 | XRP/USD | 58.968 | 0.75394 | +0.17% | 0.83x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 5946; predictions: 57382; observations: 3590866.
- Matured sampled outcomes across 1/6/24/48h: 174990; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52761727431 · **Generation:** 5946 · **Legacy run:** 52761727431
**Main quote time:** 2026-12-30T13:44:38.638235+00:00 · **Legacy report time:** 2026-12-30T13:45:19.117638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 953.74 | 97.17 | +0.26% | 0.78x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.4415 | 95.41 | -0.16% | 0.66x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD | 0.04318 | 93.96 | +0.81% | 0.65x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | PENGU/USD | 0.003533 | 86.95 | -0.31% | 0.90x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 5 | ENA/USD | 0.1255 | 82.23 | -0.08% | 1.29x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1575.46 | 68.93 | +0.08% | 0.57x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 4.6854 | 68.29 | +0.11% | 0.30x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | VVV/USD | 36.513 | 68.10 | +0.34% | 0.81x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | ALGO/USD | 0.11691 | 65.21 | -0.45% | 0.57x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 60.26 | 64.92 | +0.08% | 0.90x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD | 65.37 | 63.11 | -0.09% | 1.30x | WEAK 42/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.75394 | 58.16 | +0.17% | 0.83x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10162 | 100.00 | +1.67% | 1.03x | 17080 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1575.99 | 83.75 | +0.16% | 1.08x | 40027 | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | USELESS/USD | 0.11141 | 83.49 | +0.56% | 5.12x | 2952 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
