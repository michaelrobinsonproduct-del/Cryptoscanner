# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T03:46:26.263312+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53083456241
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3225f81936f9e2362342de4dcf45a7f1b514a3bc (atomic ledger/results publication)
**Ledger generation:** 6114 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.532 | 86.450 | 65.648 | +2.29% | +1.16% | 7.23x | 10.7 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 60.01 | 60.180 | 57.448 | +0.47% | +0.15% | 1.20x | 1.7 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 153.3266 | 58.220 | 56.290 | +0.54% | -0.24% | 1.31x | 5.0 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DOT/USD | 0.5245 | 56.659 | 40.896 | +0.58% | +0.15% | 3.75x | 1.9 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2468 | 54.538 | 39.740 | +1.77% | -0.04% | 3.02x | 8.1 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XMR/USD | 399.19 | 53.800 | 53.055 | +0.90% | -0.09% | 1.12x | 0.3 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74075 | 51.031 | 56.809 | +0.27% | -0.10% | 0.47x | 0.1 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 70.22 | 49.414 | 55.976 | +0.34% | -0.06% | 0.37x | 2.8 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | STRK/USD | 0.07747 | 42.999 | 54.767 | +0.43% | -0.70% | 0.18x | 6.5 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.003551 | 41.271 | 35.694 | +0.51% | -0.03% | 1.57x | 5.6 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.13711 | 40.164 | 48.872 | +2.06% | -0.28% | 0.27x | 6.6 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 464.92 | 30.774 | 37.611 | +0.43% | -0.06% | 0.35x | 2.2 | 2027-01-01T03:46:19.419477+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.648 | 35.532 | +1.16% | 7.23x |
| 2 | SOL/USD | 57.448 | 60.01 | +0.15% | 1.20x |
| 3 | XRP/USD | 56.809 | 0.74075 | -0.10% | 0.47x |
| 4 | TAO/USD | 56.290 | 153.3266 | -0.24% | 1.31x |
| 5 | HYPE/USD | 55.976 | 70.22 | -0.06% | 0.37x |
| 6 | STRK/USD | 54.767 | 0.07747 | -0.70% | 0.18x |
| 7 | XMR/USD | 53.055 | 399.19 | -0.09% | 1.12x |
| 8 | ONDO/USD | 48.872 | 0.13711 | -0.28% | 0.27x |
| 9 | DOT/USD | 40.896 | 0.5245 | +0.15% | 3.75x |
| 10 | TIA/USD | 39.740 | 0.2468 | -0.04% | 3.02x |
| 11 | BNB/USD | 37.611 | 464.92 | -0.06% | 0.35x |
| 12 | PENGU/USD | 35.694 | 0.003551 | -0.03% | 1.57x |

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

- Persisted scans: 6114; predictions: 59273; observations: 3692527.
- Matured sampled outcomes across 1/6/24/48h: 183582; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1367 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53083456241 · **Generation:** 6114 · **Legacy run:** 53083456241
**Main quote time:** 2027-01-01T03:46:26.263312+00:00 · **Legacy report time:** 2027-01-01T03:47:07.192925+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.532 | 86.45 | +1.16% | 7.23x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.01 | 60.18 | +0.15% | 1.20x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 153.3266 | 58.22 | -0.24% | 1.31x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | DOT/USD | 0.5245 | 56.66 | +0.15% | 3.75x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | TIA/USD | 0.2468 | 54.54 | -0.04% | 3.02x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 6 | XMR/USD | 399.19 | 53.80 | -0.09% | 1.12x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.74075 | 51.03 | -0.10% | 0.47x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | HYPE/USD | 70.22 | 49.41 | -0.06% | 0.37x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | STRK/USD | 0.07747 | 43.00 | -0.70% | 0.18x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENGU/USD | 0.003551 | 41.27 | -0.03% | 1.57x | WEAK 41/100 | HIGH 66/100 | Watch |
| 11 | ONDO/USD | 0.13711 | 40.16 | -0.28% | 0.27x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 464.92 | 30.77 | -0.06% | 0.35x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.492 | 74.53 | +1.16% | 7.23x | 9941 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.02 | 55.74 | +0.15% | 1.20x | 34973 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
