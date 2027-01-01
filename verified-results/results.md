# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T05:01:46.275427+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53091119001
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dd53471f20b771d837d1934865547adc2a27eb8f (atomic ledger/results publication)
**Ledger generation:** 6119 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.413 | 72.523 | 63.990 | +1.94% | +0.67% | 1.52x | 8.8 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0091 | 71.626 | 67.933 | +5.08% | +0.33% | 1.20x | 11.0 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.08 | 70.755 | 73.442 | +3.71% | -0.03% | 0.74x | 15.0 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5145 | 69.299 | 57.432 | +0.69% | +0.08% | 2.15x | 4.8 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 152.9696 | 60.281 | 55.118 | +0.31% | +0.49% | 1.27x | 4.1 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.03947 | 60.213 | 48.365 | +2.02% | -0.63% | 5.57x | 2.5 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006363 | 60.096 | 70.210 | +6.39% | -0.55% | 0.26x | 11.0 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 70.2 | 54.243 | 56.488 | +0.31% | -0.16% | 0.85x | 1.4 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ONDO/USD | 0.13699 | 51.411 | 48.734 | +1.97% | -0.07% | 1.30x | 5.8 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XMR/USD | 397.55 | 40.513 | 48.962 | +0.49% | -0.26% | 0.28x | 2.3 | 2027-01-01T05:01:38.287298+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.442 | 0.08 | -0.03% | 0.74x |
| 2 | DRIFT/USD | 70.210 | 0.006363 | -0.55% | 0.26x |
| 3 | MON/USD | 67.933 | 0.0091 | +0.33% | 1.20x |
| 4 | VVV/USD | 63.990 | 35.413 | +0.67% | 1.52x |
| 5 | NEAR/USD | 57.432 | 2.5145 | +0.08% | 2.15x |
| 6 | HYPE/USD | 56.488 | 70.2 | -0.16% | 0.85x |
| 7 | TAO/USD | 55.118 | 152.9696 | +0.49% | 1.27x |
| 8 | XMR/USD | 48.962 | 397.55 | -0.26% | 0.28x |
| 9 | ONDO/USD | 48.734 | 0.13699 | -0.07% | 1.30x |
| 10 | ZAMA/USD | 48.365 | 0.03947 | -0.63% | 5.57x |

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

- Persisted scans: 6119; predictions: 59323; observations: 3695557.
- Matured sampled outcomes across 1/6/24/48h: 183845; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1376 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53091119001 · **Generation:** 6119 · **Legacy run:** 53091119001
**Main quote time:** 2027-01-01T05:01:46.275427+00:00 · **Legacy report time:** 2027-01-01T05:02:36.746057+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.413 | 72.52 | +0.67% | 1.52x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.0091 | 71.63 | +0.33% | 1.20x | STRONG 76/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.08 | 70.75 | -0.03% | 0.74x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.5145 | 69.30 | +0.08% | 2.15x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 152.9696 | 60.28 | +0.49% | 1.27x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | ZAMA/USD | 0.03947 | 60.21 | -0.63% | 5.57x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 7 | DRIFT/USD | 0.006363 | 60.10 | -0.55% | 0.26x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 8 | HYPE/USD | 70.2 | 54.24 | -0.16% | 0.85x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | ONDO/USD | 0.13699 | 51.41 | -0.07% | 1.30x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 10 | XMR/USD | 397.55 | 40.51 | -0.26% | 0.28x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00908 | 76.53 | +0.33% | 1.20x | 4948 | STRONG 78/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD ⭐ | 35.364 | 62.55 | +0.67% | 1.52x | 9664 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.5149 | 55.74 | +0.08% | 2.15x | 19916 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, MON/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
