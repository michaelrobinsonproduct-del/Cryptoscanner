# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T02:38:26.924436+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47020808542
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 4792c572bc8558830753c9be464b852be4c0f09e (atomic ledger/results publication)
**Ledger generation:** 2807 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1658.22 | 74.254 | 60.437 | +0.78% | -0.24% | 3.72x | 0.1 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 59238.3 | 61.605 | 59.420 | +0.63% | -0.21% | 1.32x | 0.0 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0579353 | 61.104 | 47.305 | +0.36% | -0.24% | 5.04x | 0.1 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 70.96 | 53.840 | 59.063 | +0.68% | -0.15% | 0.56x | 1.4 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ADA/USD | 0.144746 | 52.951 | 50.892 | +0.78% | +0.07% | 1.17x | 4.1 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6638 | 51.714 | 54.244 | +0.85% | +0.08% | 0.71x | 1.5 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 182.9184 | 51.500 | 50.593 | +0.71% | -0.01% | 1.10x | 7.9 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XMR/USD | 391.81 | 50.564 | 58.760 | +0.83% | -0.64% | 0.50x | 4.1 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 776.97 | 50.546 | 59.278 | +0.91% | -0.12% | 0.19x | 4.2 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 3.1543 | 49.840 | 55.157 | +0.41% | -0.15% | 0.54x | 5.4 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | MON/USD | 0.00914 | 47.156 | 48.305 | +0.99% | -0.11% | 0.94x | 10.9 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | LINK/USD | 8.87382 | 37.225 | 44.001 | +0.33% | -0.29% | 0.47x | 3.2 | 2026-12-03T02:38:19.160668+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 60.437 | 1658.22 | -0.24% | 3.72x |
| 2 | XBT/USD | 59.420 | 59238.3 | -0.21% | 1.32x |
| 3 | ZEC/USD | 59.278 | 776.97 | -0.12% | 0.19x |
| 4 | SOL/USD | 59.063 | 70.96 | -0.15% | 0.56x |
| 5 | XMR/USD | 58.760 | 391.81 | -0.64% | 0.50x |
| 6 | NEAR/USD | 55.157 | 3.1543 | -0.15% | 0.54x |
| 7 | SUI/USD | 54.244 | 0.6638 | +0.08% | 0.71x |
| 8 | ADA/USD | 50.892 | 0.144746 | +0.07% | 1.17x |
| 9 | TAO/USD | 50.593 | 182.9184 | -0.01% | 1.10x |
| 10 | MON/USD | 48.305 | 0.00914 | -0.11% | 0.94x |
| 11 | XDG/USD | 47.305 | 0.0579353 | -0.24% | 5.04x |
| 12 | LINK/USD | 44.001 | 8.87382 | -0.29% | 0.47x |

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

- Persisted scans: 2807; predictions: 25725; observations: 1702359.
- Matured sampled outcomes across 1/6/24/48h: 71524; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 366 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47020808542 · **Generation:** 2807 · **Legacy run:** 47020808542
**Main quote time:** 2026-12-03T02:38:26.924436+00:00 · **Legacy report time:** 2026-12-03T02:39:19.830700+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1658.22 | 74.25 | -0.24% | 3.72x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 59238.3 | 61.60 | -0.21% | 1.32x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0579353 | 61.10 | -0.24% | 5.04x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 70.96 | 53.84 | -0.15% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ADA/USD ⭐ | 0.144746 | 52.95 | +0.07% | 1.17x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.6638 | 51.71 | +0.08% | 0.71x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 182.9184 | 51.50 | -0.01% | 1.10x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | XMR/USD | 391.81 | 50.56 | -0.64% | 0.50x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ZEC/USD | 776.97 | 50.55 | -0.12% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NEAR/USD | 3.1543 | 49.84 | -0.15% | 0.54x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | MON/USD | 0.00914 | 47.16 | -0.11% | 0.94x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | LINK/USD | 8.87382 | 37.23 | -0.29% | 0.47x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.144638 | 48.27 | +0.07% | 1.17x | 7773 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
