# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T22:34:07.618148+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53208980916
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4b719622846a4b4225927e624377b9042ecc81d (atomic ledger/results publication)
**Ledger generation:** 6191 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.945 | 94.279 | 94.723 | +6.35% | +0.68% | 0.61x | 9.5 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | QNT/USD | 120.35 | 93.932 | 86.412 | +5.32% | +0.83% | 1.34x | 11.6 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5814 | 87.474 | 75.858 | +3.37% | +0.15% | 2.08x | 5.4 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1248 | 71.659 | 56.702 | +2.13% | +0.72% | 2.14x | 8.0 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 71.05 | 69.219 | 64.295 | +1.53% | +0.34% | 1.32x | 2.8 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.75621 | 67.923 | 69.290 | +3.68% | -0.45% | 1.09x | 2.2 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006347 | 64.806 | 68.205 | +6.12% | +0.02% | 0.65x | 11.1 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04131 | 46.892 | 47.378 | +1.82% | +0.24% | 0.83x | 2.4 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 9 | MON/USD | 0.00879 | 39.210 | 39.720 | +1.50% | +0.34% | 0.78x | 11.4 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | TIA/USD | 0.245 | 33.443 | 35.587 | +1.03% | +0.65% | 0.46x | 8.2 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.13608 | 33.358 | 38.237 | +1.30% | +0.60% | 0.21x | 9.6 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ACU/USD | 0.1111 | 29.944 | 31.875 | +0.63% | +0.36% | 0.63x | 9.0 | 2027-01-01T22:33:59.084215+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.723 | 36.945 | +0.68% | 0.61x |
| 2 | QNT/USD | 86.412 | 120.35 | +0.83% | 1.34x |
| 3 | NEAR/USD | 75.858 | 2.5814 | +0.15% | 2.08x |
| 4 | DGAI/USD | 69.290 | 0.75621 | -0.45% | 1.09x |
| 5 | DRIFT/USD | 68.205 | 0.006347 | +0.02% | 0.65x |
| 6 | HYPE/USD | 64.295 | 71.05 | +0.34% | 1.32x |
| 7 | ENA/USD | 56.702 | 0.1248 | +0.72% | 2.14x |
| 8 | NIGHT/USD | 47.378 | 0.04131 | +0.24% | 0.83x |
| 9 | MON/USD | 39.720 | 0.00879 | +0.34% | 0.78x |
| 10 | ONDO/USD | 38.237 | 0.13608 | +0.60% | 0.21x |
| 11 | TIA/USD | 35.587 | 0.245 | +0.65% | 0.46x |
| 12 | ACU/USD | 31.875 | 0.1111 | +0.36% | 0.63x |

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

- Persisted scans: 6191; predictions: 60183; observations: 3739185.
- Matured sampled outcomes across 1/6/24/48h: 187431; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53208980916 · **Generation:** 6191 · **Legacy run:** 53208980916
**Main quote time:** 2027-01-01T22:34:07.618148+00:00 · **Legacy report time:** 2027-01-01T22:34:45.864522+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.945 | 94.28 | +0.68% | 0.61x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | QNT/USD ⭐ | 120.35 | 93.93 | +0.83% | 1.34x | STRONG 97/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5814 | 87.47 | +0.15% | 2.08x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1248 | 71.66 | +0.72% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 71.05 | 69.22 | +0.34% | 1.32x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.75621 | 67.92 | -0.45% | 1.09x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | DRIFT/USD | 0.006347 | 64.81 | +0.02% | 0.65x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 8 | NIGHT/USD | 0.04131 | 46.89 | +0.24% | 0.83x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 9 | MON/USD | 0.00879 | 39.21 | +0.34% | 0.78x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 10 | TIA/USD | 0.245 | 33.44 | +0.65% | 0.46x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 11 | ONDO/USD | 0.13608 | 33.36 | +0.60% | 0.21x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 12 | ACU/USD | 0.1111 | 29.94 | +0.36% | 0.63x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5814 | 89.45 | +0.15% | 2.08x | 21339 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | QNT/USD ⭐ | 120.33 | 88.84 | +0.83% | 1.34x | 8968 | STRONG 94/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD ⭐ | 70.98 | 68.64 | +0.34% | 1.32x | 11071 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1248 | 63.74 | +0.72% | 2.14x | 6206 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** QNT/USD, NEAR/USD, ENA/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
