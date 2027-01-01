# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T08:17:23.738080+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53111172449
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77f3c44af92988f6cfbcbd4bc2a663d5475dbbcd (atomic ledger/results publication)
**Ledger generation:** 6132 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5673 | 86.272 | 71.896 | +2.80% | -0.12% | 3.54x | 5.5 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5544 | 75.920 | 59.836 | +0.97% | +0.22% | 6.06x | 3.6 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04275 | 75.844 | 79.204 | +5.37% | -0.14% | 0.73x | 14.0 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | DRIFT/USD | 0.006673 | 75.355 | 75.551 | +11.57% | +0.09% | 0.94x | 1.5 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | VVV/USD | 35.22 | 64.306 | 61.407 | +1.39% | +0.19% | 1.20x | 4.5 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2369 | 63.283 | 67.758 | +5.01% | -0.13% | 0.62x | 8.5 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 154.0017 | 59.053 | 60.500 | +0.98% | +0.22% | 0.75x | 2.8 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 1024.51 | 58.919 | 62.610 | +1.32% | +0.33% | 0.46x | 3.3 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.08 | 54.967 | 58.270 | +0.59% | -0.05% | 0.69x | 1.7 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.74282 | 53.719 | 58.232 | +0.55% | +0.17% | 0.46x | 1.2 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00906 | 52.590 | 59.707 | +4.62% | -1.41% | 0.99x | 22.1 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 70.16 | 49.128 | 56.088 | +0.26% | -0.16% | 0.38x | 1.4 | 2027-01-01T08:17:15.900511+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.204 | 0.04275 | -0.14% | 0.73x |
| 2 | DRIFT/USD | 75.551 | 0.006673 | +0.09% | 0.94x |
| 3 | NEAR/USD | 71.896 | 2.5673 | -0.12% | 3.54x |
| 4 | WLD/USD | 67.758 | 0.2369 | -0.13% | 0.62x |
| 5 | ZEC/USD | 62.610 | 1024.51 | +0.33% | 0.46x |
| 6 | VVV/USD | 61.407 | 35.22 | +0.19% | 1.20x |
| 7 | TAO/USD | 60.500 | 154.0017 | +0.22% | 0.75x |
| 8 | SUI/USD | 59.836 | 0.5544 | +0.22% | 6.06x |
| 9 | MON/USD | 59.707 | 0.00906 | -1.41% | 0.99x |
| 10 | SOL/USD | 58.270 | 60.08 | -0.05% | 0.69x |
| 11 | XRP/USD | 58.232 | 0.74282 | +0.17% | 0.46x |
| 12 | HYPE/USD | 56.088 | 70.16 | -0.16% | 0.38x |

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

- Persisted scans: 6132; predictions: 59475; observations: 3703434.
- Matured sampled outcomes across 1/6/24/48h: 184508; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1394 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53111172449 · **Generation:** 6132 · **Legacy run:** 53111172449
**Main quote time:** 2027-01-01T08:17:23.738080+00:00 · **Legacy report time:** 2027-01-01T08:18:04.992737+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5673 | 86.27 | -0.12% | 3.54x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5544 | 75.92 | +0.22% | 6.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04275 | 75.84 | -0.14% | 0.73x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 4 | DRIFT/USD | 0.006673 | 75.35 | +0.09% | 0.94x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 5 | VVV/USD | 35.22 | 64.31 | +0.19% | 1.20x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | WLD/USD | 0.2369 | 63.28 | -0.13% | 0.62x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 154.0017 | 59.05 | +0.22% | 0.75x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 1024.51 | 58.92 | +0.33% | 0.46x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.08 | 54.97 | -0.05% | 0.69x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XRP/USD | 0.74282 | 53.72 | +0.17% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00906 | 52.59 | -1.41% | 0.99x | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing |
| 12 | HYPE/USD | 70.16 | 49.13 | -0.16% | 0.38x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.13859 | 73.86 | +0.21% | 3.21x | 8851 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5544 | 64.94 | +0.22% | 6.06x | 6652 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.125547 | 61.02 | +0.13% | 1.95x | 13243 | MODERATE 66/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
