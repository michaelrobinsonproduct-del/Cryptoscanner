# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T20:12:17.361463+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51658181029
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 676281a2aaf5620ba312065fdf91d34fff450e6f (atomic ledger/results publication)
**Ledger generation:** 5307 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002992 | 102.344 | 86.843 | +7.16% | +0.10% | 3.25x | 6.7 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 744.49 | 76.266 | 83.523 | +4.60% | -0.76% | 0.65x | 7.4 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | VVV/USD | 33.092 | 74.568 | 69.799 | +2.14% | +0.09% | 1.43x | 0.3 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48238.1 | 72.877 | 73.359 | +2.62% | -0.04% | 0.97x | 0.0 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | GBP/USD | 1.27887 | 68.932 | 57.073 | +0.32% | -0.03% | 2.20x | 0.3 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79332 | 64.376 | 71.656 | +2.46% | -0.34% | 0.44x | 1.1 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11147 | 60.828 | 64.659 | +2.42% | +0.26% | 0.49x | 7.2 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 59.68 | 60.418 | 60.315 | +0.88% | -0.02% | 1.02x | 1.7 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.877 | 55.746 | 42.473 | +0.58% | -0.07% | 2.36x | 3.4 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.0822 | 54.349 | 60.987 | +4.05% | -0.13% | 0.40x | 4.9 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.116962 | 52.435 | 58.845 | +1.52% | -0.15% | 0.44x | 0.1 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1528.7 | 49.025 | 56.415 | +0.27% | -0.08% | 0.30x | 1.0 | 2026-12-24T20:12:11.068961+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 86.843 | 0.002992 | +0.10% | 3.25x |
| 2 | ZEC/USD | 83.523 | 744.49 | -0.76% | 0.65x |
| 3 | XBT/USD | 73.359 | 48238.1 | -0.04% | 0.97x |
| 4 | XRP/USD | 71.656 | 0.79332 | -0.34% | 0.44x |
| 5 | VVV/USD | 69.799 | 33.092 | +0.09% | 1.43x |
| 6 | ALGO/USD | 64.659 | 0.11147 | +0.26% | 0.49x |
| 7 | CC/USD | 60.987 | 0.0822 | -0.13% | 0.40x |
| 8 | SOL/USD | 60.315 | 59.68 | -0.02% | 1.02x |
| 9 | XLM/USD | 58.845 | 0.116962 | -0.15% | 0.44x |
| 10 | GBP/USD | 57.073 | 1.27887 | -0.03% | 2.20x |
| 11 | ETH/USD | 56.415 | 1528.7 | -0.08% | 0.30x |
| 12 | AVAX/USD | 42.473 | 5.877 | -0.07% | 2.36x |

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

- Persisted scans: 5307; predictions: 51426; observations: 3204933.
- Matured sampled outcomes across 1/6/24/48h: 152386; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1125 (sampled only; not a success-rate estimate).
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

**Writer:** 51658181029 · **Generation:** 5307 · **Legacy run:** 51658181029
**Main quote time:** 2026-12-24T20:12:17.361463+00:00 · **Legacy report time:** 2026-12-24T20:12:46.822425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002992 | 102.34 | +0.10% | 3.25x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 744.49 | 76.27 | -0.76% | 0.65x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | VVV/USD ⭐ | 33.092 | 74.57 | +0.09% | 1.43x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 48238.1 | 72.88 | -0.04% | 0.97x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | GBP/USD | 1.27887 | 68.93 | -0.03% | 2.20x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.79332 | 64.38 | -0.34% | 0.44x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | ALGO/USD | 0.11147 | 60.83 | +0.26% | 0.49x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 59.68 | 60.42 | -0.02% | 1.02x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | AVAX/USD | 5.877 | 55.75 | -0.07% | 2.36x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.0822 | 54.35 | -0.13% | 0.40x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XLM/USD | 0.116962 | 52.43 | -0.15% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ETH/USD | 1528.7 | 49.03 | -0.08% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002992 | 87.41 | +0.10% | 3.25x | 7340 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 33.074 | 63.96 | +0.09% | 1.43x | 10639 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
