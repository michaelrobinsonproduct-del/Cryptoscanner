# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T19:42:27.945374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49016945538
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f87e099a258a5b018296354e7926577c294daff8 (atomic ledger/results publication)
**Ledger generation:** 3932 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.88 | 73.489 | 75.836 | +3.16% | +0.43% | 0.55x | 2.5 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 47723 | 71.057 | 66.777 | +1.68% | -0.04% | 1.45x | 0.0 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1462.16 | 69.135 | 61.421 | +0.92% | -0.01% | 1.78x | 0.1 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.47 | 67.846 | 56.329 | +0.31% | -0.12% | 2.21x | 1.7 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.728 | 57.615 | 43.980 | +0.85% | -0.02% | 2.37x | 3.5 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78009 | 57.072 | 60.362 | +0.78% | -0.08% | 0.71x | 0.1 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | JUP/USD | 0.20245 | 53.621 | 53.687 | +3.66% | +0.14% | 0.92x | 9.4 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ZEC/USD | 723.83 | 52.148 | 59.931 | +0.96% | -0.44% | 0.44x | 3.6 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04685 | 48.365 | 38.139 | +0.47% | -0.21% | 2.13x | 2.1 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRX/USD | 0.272405 | 45.195 | 48.801 | +1.77% | -0.03% | 0.65x | 0.5 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | BNB/USD | 449.52 | 42.413 | 40.337 | +0.90% | -0.02% | 1.22x | 1.6 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | FARTCOIN/USD | 0.05621 | 41.961 | 26.782 | +0.48% | +0.04% | 3.79x | 16.0 | 2026-12-12T19:42:19.238896+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 75.836 | 39.88 | +0.43% | 0.55x |
| 2 | XBT/USD | 66.777 | 47723 | -0.04% | 1.45x |
| 3 | ETH/USD | 61.421 | 1462.16 | -0.01% | 1.78x |
| 4 | XRP/USD | 60.362 | 0.78009 | -0.08% | 0.71x |
| 5 | ZEC/USD | 59.931 | 723.83 | -0.44% | 0.44x |
| 6 | SOL/USD | 56.329 | 57.47 | -0.12% | 2.21x |
| 7 | JUP/USD | 53.687 | 0.20245 | +0.14% | 0.92x |
| 8 | TRX/USD | 48.801 | 0.272405 | -0.03% | 0.65x |
| 9 | AVAX/USD | 43.980 | 5.728 | -0.02% | 2.37x |
| 10 | BNB/USD | 40.337 | 449.52 | -0.02% | 1.22x |
| 11 | HBAR/USD | 38.139 | 0.04685 | -0.21% | 2.13x |
| 12 | FARTCOIN/USD | 26.782 | 0.05621 | +0.04% | 3.79x |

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

- Persisted scans: 3932; predictions: 37421; observations: 2379420.
- Matured sampled outcomes across 1/6/24/48h: 108797; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 863 (sampled only; not a success-rate estimate).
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

**Writer:** 49016945538 · **Generation:** 3932 · **Legacy run:** 49016945538
**Main quote time:** 2026-12-12T19:42:27.945374+00:00 · **Legacy report time:** 2026-12-12T19:43:07.381411+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.88 | 73.49 | +0.43% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD | 47723 | 71.06 | -0.04% | 1.45x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1462.16 | 69.14 | -0.01% | 1.78x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.47 | 67.85 | -0.12% | 2.21x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | AVAX/USD | 5.728 | 57.61 | -0.02% | 2.37x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78009 | 57.07 | -0.08% | 0.71x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | JUP/USD | 0.20245 | 53.62 | +0.14% | 0.92x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 8 | ZEC/USD | 723.83 | 52.15 | -0.44% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | HBAR/USD | 0.04685 | 48.37 | -0.21% | 2.13x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 10 | TRX/USD | 0.272405 | 45.19 | -0.03% | 0.65x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | BNB/USD | 449.52 | 42.41 | -0.02% | 1.22x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | FARTCOIN/USD | 0.05621 | 41.96 | +0.04% | 3.79x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0074 | 82.36 | +3.94% | 1.15x | 3059 | STRONG 71/100 | VERY_HIGH 83/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
