# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T13:07:54.507103+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47826595647
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 363e64e368024722d3abad325714b8dc9636c5c3 (atomic ledger/results publication)
**Ledger generation:** 3392 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.79072 | 74.257 | 74.521 | +2.80% | -0.00% | 0.98x | 0.1 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XMR/USD | 311.87 | 73.582 | 77.070 | +4.57% | -0.26% | 0.78x | 19.9 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ETH/USD | 1465.33 | 71.971 | 71.466 | +2.42% | +0.26% | 0.92x | 1.0 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.628e-06 | 70.105 | 77.359 | +3.39% | -0.30% | 0.43x | 2.8 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0492204 | 67.934 | 56.213 | +0.45% | +0.09% | 2.13x | 3.9 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.122 | 67.880 | 62.378 | +1.96% | +0.15% | 1.47x | 4.7 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.130008 | 65.380 | 58.763 | +0.87% | +0.28% | 1.52x | 4.6 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 46833.6 | 65.201 | 61.747 | +0.97% | +0.05% | 1.32x | 0.0 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02682 | 61.885 | 54.225 | +2.80% | -1.47% | 3.86x | 11.2 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.265852 | 60.453 | 58.928 | +0.77% | +0.05% | 1.13x | 2.2 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | VVV/USD | 23.868 | 58.507 | 56.851 | +1.71% | +0.46% | 0.94x | 7.1 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 61.58 | 58.391 | 59.110 | +0.70% | +0.10% | 0.88x | 1.6 | 2026-12-07T13:07:47.377678+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 77.359 | 3.628e-06 | -0.30% | 0.43x |
| 2 | XMR/USD | 77.070 | 311.87 | -0.26% | 0.78x |
| 3 | XRP/USD | 74.521 | 0.79072 | -0.00% | 0.98x |
| 4 | ETH/USD | 71.466 | 1465.33 | +0.26% | 0.92x |
| 5 | XLM/USD | 62.378 | 0.122 | +0.15% | 1.47x |
| 6 | XBT/USD | 61.747 | 46833.6 | +0.05% | 1.32x |
| 7 | SOL/USD | 59.110 | 61.58 | +0.10% | 0.88x |
| 8 | TRX/USD | 58.928 | 0.265852 | +0.05% | 1.13x |
| 9 | ADA/USD | 58.763 | 0.130008 | +0.28% | 1.52x |
| 10 | VVV/USD | 56.851 | 23.868 | +0.46% | 0.94x |
| 11 | XDG/USD | 56.213 | 0.0492204 | +0.09% | 2.13x |
| 12 | KAS/USD | 54.225 | 0.02682 | -1.47% | 3.86x |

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

- Persisted scans: 3392; predictions: 31628; observations: 2057400.
- Matured sampled outcomes across 1/6/24/48h: 89909; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47826595647 · **Generation:** 3392 · **Legacy run:** 47826595647
**Main quote time:** 2026-12-07T13:07:54.507103+00:00 · **Legacy report time:** 2026-12-07T13:08:21.880647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.79072 | 74.26 | -0.00% | 0.98x | WEAK 42/100 | HIGH 68/100 | Watch |
| 2 | XMR/USD | 311.87 | 73.58 | -0.26% | 0.78x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 3 | ETH/USD | 1465.33 | 71.97 | +0.26% | 0.92x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD | 3.628e-06 | 70.10 | -0.30% | 0.43x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD | 0.0492204 | 67.93 | +0.09% | 2.13x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD ⭐ | 0.122 | 67.88 | +0.15% | 1.47x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.130008 | 65.38 | +0.28% | 1.52x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 46833.6 | 65.20 | +0.05% | 1.32x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 9 | KAS/USD | 0.02682 | 61.89 | -1.47% | 3.86x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 10 | TRX/USD | 0.265852 | 60.45 | +0.05% | 1.13x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | VVV/USD | 23.868 | 58.51 | +0.46% | 0.94x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 61.58 | 58.39 | +0.10% | 0.88x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122072 | 68.95 | +0.15% | 1.47x | 9616 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
