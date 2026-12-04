# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:35:12.875265+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47334726351
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c1e1d12d4f4a5a82bf2cd80d354d7b3f1e6f51cf (atomic ledger/results publication)
**Ledger generation:** 2998 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002621 | 70.376 | 47.430 | +0.96% | +1.59% | 8.91x | 11.5 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.03474 | 66.290 | 60.692 | +1.64% | +0.40% | 1.36x | 11.6 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40749 | 65.410 | 44.276 | +1.41% | +1.61% | 2.31x | 9.8 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8272 | 53.743 | 46.413 | +1.06% | +1.77% | 0.85x | 6.1 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DCR/USD | 9.868 | 53.621 | 35.511 | +0.67% | +0.62% | 8.70x | 1.0 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FET/USD | 0.1183 | 49.790 | 31.386 | +0.42% | +0.68% | 8.15x | 16.9 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XPL/USD | 0.04632 | 47.719 | 37.334 | +1.33% | +0.30% | 1.89x | 10.8 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 8 | GALA/USD | 0.001338 | 37.896 | 27.639 | +0.60% | +1.21% | 1.42x | 15.0 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | MEGA/USD | 0.03794 | 35.797 | 45.684 | +3.01% | -3.49% | 1.75x | 13.2 | 2026-12-04T12:35:04.359326+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 60.692 | 0.03474 | +0.40% | 1.36x |
| 2 | PUMP/USD | 47.430 | 0.002621 | +1.59% | 8.91x |
| 3 | TRUMP/USD | 46.413 | 0.8272 | +1.77% | 0.85x |
| 4 | MEGA/USD | 45.684 | 0.03794 | -3.49% | 1.75x |
| 5 | ASTER/USD | 44.276 | 0.40749 | +1.61% | 2.31x |
| 6 | XPL/USD | 37.334 | 0.04632 | +0.30% | 1.89x |
| 7 | DCR/USD | 35.511 | 9.868 | +0.62% | 8.70x |
| 8 | FET/USD | 31.386 | 0.1183 | +0.68% | 8.15x |
| 9 | GALA/USD | 27.639 | 0.001338 | +1.21% | 1.42x |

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

- Persisted scans: 2998; predictions: 27332; observations: 1818649.
- Matured sampled outcomes across 1/6/24/48h: 75204; gap abstentions: 29886. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47334726351 · **Generation:** 2998 · **Legacy run:** 47334726351
**Main quote time:** 2026-12-04T12:35:12.875265+00:00 · **Legacy report time:** 2026-12-04T12:36:01.747128+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002621 | 70.38 | +1.59% | 8.91x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.03474 | 66.29 | +0.40% | 1.36x | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40749 | 65.41 | +1.61% | 2.31x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD | 0.8272 | 53.74 | +1.77% | 0.85x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | DCR/USD | 9.868 | 53.62 | +0.62% | 8.70x | STRONG 82/100 | HIGH 67/100 | Watch |
| 6 | FET/USD | 0.1183 | 49.79 | +0.68% | 8.15x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | XPL/USD | 0.04632 | 47.72 | +0.30% | 1.89x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 8 | GALA/USD | 0.001338 | 37.90 | +1.21% | 1.42x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 9 | MEGA/USD | 0.03794 | 35.80 | -3.49% | 1.75x | WEAK 33/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10702 | 98.49 | +2.24% | 2.70x | 45256 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | ASTER/USD ⭐ | 0.40749 | 54.56 | +1.61% | 2.31x | 8840 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.03455 | 52.63 | +0.40% | 1.36x | 25952 | STRONG 76/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD, ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
