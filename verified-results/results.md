# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T01:22:38.627790+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50423853340
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8f24aac9d8b8a0943a36534b7f7dbce5edf8d034 (atomic ledger/results publication)
**Ledger generation:** 4635 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 362.78 | 77.711 | 62.200 | +1.34% | +0.10% | 4.35x | 4.4 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.15e-06 | 72.725 | 83.661 | +4.82% | -0.53% | 0.17x | 4.8 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TAO/USD | 168.5579 | 69.540 | 69.306 | +2.64% | +0.31% | 0.87x | 8.3 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002767 | 65.493 | 47.402 | +0.88% | +0.62% | 3.52x | 3.6 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 46243.8 | 65.329 | 63.317 | +1.19% | -0.00% | 1.20x | 0.0 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XLM/USD | 0.119059 | 63.446 | 59.554 | +0.86% | +0.03% | 1.37x | 2.9 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1545.68 | 63.371 | 69.008 | +2.05% | +0.01% | 0.43x | 0.7 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 58.94 | 62.843 | 69.319 | +2.17% | -0.05% | 0.38x | 1.7 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.132732 | 60.916 | 58.493 | +1.25% | +0.33% | 1.08x | 3.7 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1501 | 60.819 | 64.760 | +5.78% | -0.20% | 0.71x | 13.3 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.3882 | 60.755 | 62.445 | +1.45% | +0.58% | 0.54x | 5.4 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 447.39 | 59.657 | 47.959 | +1.15% | +0.25% | 2.05x | 0.2 | 2026-12-19T01:22:31.837749+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 83.661 | 4.15e-06 | -0.53% | 0.17x |
| 2 | SOL/USD | 69.319 | 58.94 | -0.05% | 0.38x |
| 3 | TAO/USD | 69.306 | 168.5579 | +0.31% | 0.87x |
| 4 | ETH/USD | 69.008 | 1545.68 | +0.01% | 0.43x |
| 5 | PONS/USD | 64.760 | 0.1501 | -0.20% | 0.71x |
| 6 | XBT/USD | 63.317 | 46243.8 | -0.00% | 1.20x |
| 7 | NEAR/USD | 62.445 | 2.3882 | +0.58% | 0.54x |
| 8 | XMR/USD | 62.200 | 362.78 | +0.10% | 4.35x |
| 9 | XLM/USD | 59.554 | 0.119059 | +0.03% | 1.37x |
| 10 | ADA/USD | 58.493 | 0.132732 | +0.33% | 1.08x |
| 11 | BNB/USD | 47.959 | 447.39 | +0.25% | 2.05x |
| 12 | PUMP/USD | 47.402 | 0.002767 | +0.62% | 3.52x |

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

- Persisted scans: 4635; predictions: 45484; observations: 2801009.
- Matured sampled outcomes across 1/6/24/48h: 135022; gap abstentions: 43006. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50423853340 · **Generation:** 4635 · **Legacy run:** 50423853340
**Main quote time:** 2026-12-19T01:22:38.627790+00:00 · **Legacy report time:** 2026-12-19T01:23:15.334178+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 362.78 | 77.71 | +0.10% | 4.35x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 4.15e-06 | 72.73 | -0.53% | 0.17x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | TAO/USD | 168.5579 | 69.54 | +0.31% | 0.87x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD | 0.002767 | 65.49 | +0.62% | 3.52x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 46243.8 | 65.33 | -0.00% | 1.20x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | XLM/USD | 0.119059 | 63.45 | +0.03% | 1.37x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1545.68 | 63.37 | +0.01% | 0.43x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 58.94 | 62.84 | -0.05% | 0.38x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.132732 | 60.92 | +0.33% | 1.08x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | PONS/USD | 0.1501 | 60.82 | -0.20% | 0.71x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 11 | NEAR/USD | 2.3882 | 60.75 | +0.58% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 447.39 | 59.66 | +0.25% | 2.05x | STRONG 85/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 362.93 | 69.77 | +0.10% | 4.35x | 10917 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
