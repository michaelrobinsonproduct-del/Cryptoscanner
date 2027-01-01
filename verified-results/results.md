# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T09:02:06.023540+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53115837834
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a9cf5180cd5f8eeae1a28312eaf611d3f1ad046 (atomic ledger/results publication)
**Ledger generation:** 6135 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04308 | 104.087 | 90.734 | +6.19% | +0.63% | 2.02x | 2.3 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2345 | 75.997 | 60.143 | +3.94% | +0.17% | 6.53x | 8.5 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 60.2 | 74.180 | 59.677 | +0.79% | -0.10% | 3.31x | 1.7 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 35.133 | 74.022 | 58.865 | +1.14% | +0.03% | 5.18x | 5.4 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5811 | 72.546 | 76.358 | +3.36% | -0.13% | 0.68x | 4.3 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5524 | 71.948 | 58.302 | +0.60% | -0.27% | 12.91x | 1.8 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STRK/USD | 0.07867 | 66.945 | 59.319 | +1.98% | +0.13% | 1.70x | 19.1 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5315 | 66.365 | 50.234 | +1.92% | +0.23% | 17.76x | 1.9 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74285 | 64.948 | 58.731 | +0.55% | -0.00% | 1.62x | 0.3 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZEC/USD | 1019.95 | 63.435 | 59.446 | +0.87% | -0.17% | 1.49x | 3.3 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0462454 | 62.792 | 49.184 | +0.39% | -0.28% | 3.33x | 0.6 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.06234 | 57.133 | 66.338 | +4.53% | -0.86% | 0.51x | 11.2 | 2027-01-01T09:01:57.288941+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.734 | 0.04308 | +0.63% | 2.02x |
| 2 | NEAR/USD | 76.358 | 2.5811 | -0.13% | 0.68x |
| 3 | FARTCOIN/USD | 66.338 | 0.06234 | -0.86% | 0.51x |
| 4 | WLD/USD | 60.143 | 0.2345 | +0.17% | 6.53x |
| 5 | SOL/USD | 59.677 | 60.2 | -0.10% | 3.31x |
| 6 | ZEC/USD | 59.446 | 1019.95 | -0.17% | 1.49x |
| 7 | STRK/USD | 59.319 | 0.07867 | +0.13% | 1.70x |
| 8 | VVV/USD | 58.865 | 35.133 | +0.03% | 5.18x |
| 9 | XRP/USD | 58.731 | 0.74285 | -0.00% | 1.62x |
| 10 | SUI/USD | 58.302 | 0.5524 | -0.27% | 12.91x |
| 11 | DOT/USD | 50.234 | 0.5315 | +0.23% | 17.76x |
| 12 | XDG/USD | 49.184 | 0.0462454 | -0.28% | 3.33x |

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

- Persisted scans: 6135; predictions: 59511; observations: 3705252.
- Matured sampled outcomes across 1/6/24/48h: 184633; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1396 (sampled only; not a success-rate estimate).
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

**Writer:** 53115837834 · **Generation:** 6135 · **Legacy run:** 53115837834
**Main quote time:** 2027-01-01T09:02:06.023540+00:00 · **Legacy report time:** 2027-01-01T09:02:55.469564+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04308 | 104.09 | +0.63% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2345 | 76.00 | +0.17% | 6.53x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 60.2 | 74.18 | -0.10% | 3.31x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 35.133 | 74.02 | +0.03% | 5.18x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD | 2.5811 | 72.55 | -0.13% | 0.68x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD | 0.5524 | 71.95 | -0.27% | 12.91x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | STRK/USD ⭐ | 0.07867 | 66.95 | +0.13% | 1.70x | STRONG 73/100 | HIGH 61/100 | Watch |
| 8 | DOT/USD ⭐ | 0.5315 | 66.36 | +0.23% | 17.76x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD | 0.74285 | 64.95 | -0.00% | 1.62x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | ZEC/USD | 1019.95 | 63.43 | -0.17% | 1.49x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0462454 | 62.79 | -0.28% | 3.33x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | FARTCOIN/USD | 0.06234 | 57.13 | -0.86% | 0.51x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04308 | 97.49 | +0.63% | 2.02x | 16520 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2345 | 81.93 | +0.17% | 6.53x | 4484 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | DRIFT/USD | 0.006835 | 79.50 | +2.29% | 1.45x | 5890 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 4 | DOT/USD ⭐ | 0.5315 | 69.58 | +0.23% | 17.76x | 8066 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.07864 | 63.51 | +0.13% | 1.70x | 12288 | STRONG 72/100 | HIGH 61/100 | Watch |

**Same-run overlap:** NIGHT/USD, WLD/USD, STRK/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
