# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T06:25:38.483004+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49076050500
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bccbf260d9075d20e3a7a74c50e973b86bcf200a (atomic ledger/results publication)
**Ledger generation:** 3978 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02368 | 103.720 | 70.145 | +6.28% | +3.71% | 20.70x | 21.2 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79087 | 81.957 | 66.888 | +1.76% | +0.01% | 2.81x | 0.9 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002479 | 78.795 | 67.982 | +5.31% | +1.02% | 1.57x | 8.1 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 61.7 | 76.950 | 81.834 | +4.06% | +0.00% | 0.51x | 3.2 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 23.824 | 76.379 | 79.184 | +6.99% | +0.66% | 0.39x | 7.1 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0379 | 74.498 | 83.498 | +6.64% | -0.46% | 0.33x | 5.7 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 58.09 | 73.930 | 65.539 | +1.75% | -0.09% | 1.88x | 3.4 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1489.72 | 70.037 | 70.436 | +2.21% | +0.03% | 0.94x | 0.1 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5529 | 64.663 | 50.296 | +2.75% | -0.13% | 2.93x | 1.8 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ZEC/USD | 728.84 | 64.650 | 67.157 | +2.08% | -0.38% | 0.94x | 4.8 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LINK/USD | 7.2718 | 64.606 | 58.775 | +2.04% | -0.03% | 1.60x | 2.8 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 48513.8 | 64.079 | 68.388 | +1.91% | +0.14% | 0.50x | 0.0 | 2026-12-13T06:25:32.020649+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 83.498 | 4.0379 | -0.46% | 0.33x |
| 2 | HYPE/USD | 81.834 | 61.7 | +0.00% | 0.51x |
| 3 | VVV/USD | 79.184 | 23.824 | +0.66% | 0.39x |
| 4 | ETH/USD | 70.436 | 1489.72 | +0.03% | 0.94x |
| 5 | KAS/USD | 70.145 | 0.02368 | +3.71% | 20.70x |
| 6 | XBT/USD | 68.388 | 48513.8 | +0.14% | 0.50x |
| 7 | PUMP/USD | 67.982 | 0.002479 | +1.02% | 1.57x |
| 8 | ZEC/USD | 67.157 | 728.84 | -0.38% | 0.94x |
| 9 | XRP/USD | 66.888 | 0.79087 | +0.01% | 2.81x |
| 10 | SOL/USD | 65.539 | 58.09 | -0.09% | 1.88x |
| 11 | LINK/USD | 58.775 | 7.2718 | -0.03% | 1.60x |
| 12 | DOT/USD | 50.296 | 0.5529 | -0.13% | 2.93x |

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

- Persisted scans: 3978; predictions: 37964; observations: 2407112.
- Matured sampled outcomes across 1/6/24/48h: 110995; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 906 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49076050500 · **Generation:** 3978 · **Legacy run:** 49076050500
**Main quote time:** 2026-12-13T06:25:38.483004+00:00 · **Legacy report time:** 2026-12-13T06:26:23.470743+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02368 | 103.72 | +3.71% | 20.70x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | XRP/USD | 0.79087 | 81.96 | +0.01% | 2.81x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD | 0.002479 | 78.80 | +1.02% | 1.57x | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD | 61.7 | 76.95 | +0.00% | 0.51x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 23.824 | 76.38 | +0.66% | 0.39x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 6 | UNI/USD | 4.0379 | 74.50 | -0.46% | 0.33x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 58.09 | 73.93 | -0.09% | 1.88x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1489.72 | 70.04 | +0.03% | 0.94x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | DOT/USD | 0.5529 | 64.66 | -0.13% | 2.93x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 10 | ZEC/USD | 728.84 | 64.65 | -0.38% | 0.94x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | LINK/USD | 7.2718 | 64.61 | -0.03% | 1.60x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 48513.8 | 64.08 | +0.14% | 0.50x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02353 | 90.02 | +3.71% | 20.70x | 3618 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
