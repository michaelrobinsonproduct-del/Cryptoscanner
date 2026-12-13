# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T23:11:11.305917+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49176405739
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25914ebf5682ecf319cc5d7e86f7b117029f3b6b (atomic ledger/results publication)
**Ledger generation:** 4049 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.7 | 96.914 | 82.643 | +4.06% | -0.15% | 7.09x | 1.6 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5118 | 79.930 | 64.731 | +1.56% | +0.04% | 3.88x | 2.4 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1476.81 | 68.159 | 64.235 | +1.32% | +0.16% | 1.31x | 0.1 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 23.45 | 64.856 | 72.170 | +5.31% | +0.35% | 0.09x | 9.8 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78826 | 61.286 | 64.282 | +1.43% | +0.04% | 0.68x | 1.4 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 725.63 | 60.374 | 64.757 | +1.63% | -0.27% | 0.70x | 3.3 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 47832.6 | 58.843 | 58.370 | +0.48% | +0.08% | 1.00x | 0.0 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DOT/USD | 0.559 | 58.508 | 58.194 | +3.88% | +0.43% | 0.82x | 1.8 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 9 | LTC/USD | 39.99 | 57.575 | 56.245 | +0.38% | +0.33% | 0.97x | 2.5 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 57.62 | 55.248 | 60.630 | +0.93% | +0.02% | 0.45x | 1.7 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.27638 | 53.413 | 43.580 | +1.33% | +0.03% | 1.97x | 1.4 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | MODERATE 62/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02683 | 52.927 | 62.766 | +5.05% | -0.97% | 0.50x | 11.2 | 2026-12-13T23:11:02.365596+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.643 | 61.7 | -0.15% | 7.09x |
| 2 | VVV/USD | 72.170 | 23.45 | +0.35% | 0.09x |
| 3 | ZEC/USD | 64.757 | 725.63 | -0.27% | 0.70x |
| 4 | NEAR/USD | 64.731 | 2.5118 | +0.04% | 3.88x |
| 5 | XRP/USD | 64.282 | 0.78826 | +0.04% | 0.68x |
| 6 | ETH/USD | 64.235 | 1476.81 | +0.16% | 1.31x |
| 7 | XPL/USD | 62.766 | 0.02683 | -0.97% | 0.50x |
| 8 | SOL/USD | 60.630 | 57.62 | +0.02% | 0.45x |
| 9 | XBT/USD | 58.370 | 47832.6 | +0.08% | 1.00x |
| 10 | DOT/USD | 58.194 | 0.559 | +0.43% | 0.82x |
| 11 | LTC/USD | 56.245 | 39.99 | +0.33% | 0.97x |
| 12 | TRX/USD | 43.580 | 0.27638 | +0.03% | 1.97x |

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

- Persisted scans: 4049; predictions: 38816; observations: 2449854.
- Matured sampled outcomes across 1/6/24/48h: 114475; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49176405739 · **Generation:** 4049 · **Legacy run:** 49176405739
**Main quote time:** 2026-12-13T23:11:11.305917+00:00 · **Legacy report time:** 2026-12-13T23:11:58.344213+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.7 | 96.91 | -0.15% | 7.09x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.5118 | 79.93 | +0.04% | 3.88x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1476.81 | 68.16 | +0.16% | 1.31x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 23.45 | 64.86 | +0.35% | 0.09x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.78826 | 61.29 | +0.04% | 0.68x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 725.63 | 60.37 | -0.27% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 47832.6 | 58.84 | +0.08% | 1.00x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | DOT/USD | 0.559 | 58.51 | +0.43% | 0.82x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 9 | LTC/USD | 39.99 | 57.58 | +0.33% | 0.97x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 57.62 | 55.25 | +0.02% | 0.45x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.27638 | 53.41 | +0.03% | 1.97x | MODERATE 62/100 | HIGH 60/100 | Watch |
| 12 | XPL/USD | 0.02683 | 52.93 | -0.97% | 0.50x | WEAK 26/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1474.45 | 67.54 | +0.16% | 1.31x | 29159 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
