# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T18:16:10.654295+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49008175401
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54dc8ade9df0211c2e867bf68f9b752c72a98f97 (atomic ledger/results publication)
**Ledger generation:** 3926 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.77 | 70.438 | 72.583 | +2.87% | -0.43% | 1.00x | 5.0 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 47800.2 | 64.265 | 67.928 | +1.85% | -0.18% | 0.72x | 0.0 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026681 | 63.486 | 49.940 | +3.28% | -0.29% | 4.94x | 7.5 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004255 | 62.285 | 66.666 | +6.03% | -1.34% | 1.23x | 14.1 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 36/100 | EXTREME 90/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.78176 | 59.366 | 61.744 | +0.99% | -0.17% | 0.85x | 0.4 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 57.48 | 58.665 | 55.581 | +0.33% | -0.40% | 1.51x | 3.5 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 727.27 | 55.627 | 64.260 | +1.44% | -0.01% | 0.14x | 1.7 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LIGHTER/USD | 1.949 | 55.408 | 52.370 | +3.78% | -0.92% | 1.76x | 10.3 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ETH/USD | 1461.62 | 53.514 | 61.160 | +0.88% | -0.07% | 0.27x | 0.1 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5812 | 51.550 | 46.689 | +0.69% | -0.21% | 1.59x | 1.7 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZBCN/USD | 0.001393 | 50.053 | 50.836 | +5.45% | -1.97% | 1.91x | 36.0 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 30/100 | EXTREME 89/100 | Do nothing | WATCH |
| 12 | BNB/USD | 449.99 | 43.394 | 40.835 | +1.00% | -0.17% | 1.34x | 2.0 | 2026-12-12T18:16:03.133741+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 72.583 | 39.77 | -0.43% | 1.00x |
| 2 | XBT/USD | 67.928 | 47800.2 | -0.18% | 0.72x |
| 3 | FLR/USD | 66.666 | 0.004255 | -1.34% | 1.23x |
| 4 | ZEC/USD | 64.260 | 727.27 | -0.01% | 0.14x |
| 5 | XRP/USD | 61.744 | 0.78176 | -0.17% | 0.85x |
| 6 | ETH/USD | 61.160 | 1461.62 | -0.07% | 0.27x |
| 7 | SOL/USD | 55.581 | 57.48 | -0.40% | 1.51x |
| 8 | LIGHTER/USD | 52.370 | 1.949 | -0.92% | 1.76x |
| 9 | ZBCN/USD | 50.836 | 0.001393 | -1.97% | 1.91x |
| 10 | SENT/USD | 49.940 | 0.026681 | -0.29% | 4.94x |
| 11 | SUI/USD | 46.689 | 0.5812 | -0.21% | 1.59x |
| 12 | BNB/USD | 40.835 | 449.99 | -0.17% | 1.34x |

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

- Persisted scans: 3926; predictions: 37349; observations: 2375811.
- Matured sampled outcomes across 1/6/24/48h: 108473; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 850 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49008175401 · **Generation:** 3926 · **Legacy run:** 49008175401
**Main quote time:** 2026-12-12T18:16:10.654295+00:00 · **Legacy report time:** 2026-12-12T18:16:57.111526+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.77 | 70.44 | -0.43% | 1.00x | WEAK 40/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD | 47800.2 | 64.26 | -0.18% | 0.72x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 3 | SENT/USD | 0.026681 | 63.49 | -0.29% | 4.94x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 4 | FLR/USD | 0.004255 | 62.28 | -1.34% | 1.23x | WEAK 36/100 | EXTREME 90/100 | Do nothing |
| 5 | XRP/USD | 0.78176 | 59.37 | -0.17% | 0.85x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 57.48 | 58.67 | -0.40% | 1.51x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 727.27 | 55.63 | -0.01% | 0.14x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LIGHTER/USD | 1.949 | 55.41 | -0.92% | 1.76x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 9 | ETH/USD | 1461.62 | 53.51 | -0.07% | 0.27x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5812 | 51.55 | -0.21% | 1.59x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | ZBCN/USD | 0.001393 | 50.05 | -1.97% | 1.91x | WEAK 30/100 | EXTREME 89/100 | Do nothing |
| 12 | BNB/USD | 449.99 | 43.39 | -0.17% | 1.34x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
