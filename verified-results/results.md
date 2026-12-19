# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T15:02:32.197796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50501541821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c5036ab54316da7dcc53b2428dd8428114868b1 (atomic ledger/results publication)
**Ledger generation:** 4691 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.36 | 102.231 | 86.569 | +4.63% | +0.13% | 7.53x | 1.7 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 178.6666 | 92.376 | 95.261 | +8.79% | +0.11% | 0.66x | 9.5 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.16e-06 | 87.335 | 85.569 | +5.08% | -0.33% | 1.34x | 4.8 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 375.83 | 85.439 | 84.733 | +4.99% | +0.58% | 0.78x | 10.4 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03828 | 80.550 | 90.528 | +6.69% | -0.49% | 0.25x | 5.2 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 47263.2 | 78.598 | 78.932 | +3.42% | -0.18% | 1.06x | 0.0 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 42.98 | 77.724 | 73.941 | +2.87% | +0.21% | 1.27x | 2.3 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79784 | 76.778 | 79.760 | +3.61% | +0.03% | 0.69x | 1.0 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2552 | 74.504 | 81.873 | +8.78% | -0.39% | 0.46x | 7.8 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0498271 | 73.699 | 76.072 | +4.05% | -0.07% | 0.80x | 0.7 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1559.21 | 71.388 | 74.880 | +2.95% | -0.24% | 0.77x | 1.5 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6053 | 70.645 | 71.596 | +2.49% | -0.07% | 0.94x | 1.7 | 2026-12-19T15:02:25.838532+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.261 | 178.6666 | +0.11% | 0.66x |
| 2 | NIGHT/USD | 90.528 | 0.03828 | -0.49% | 0.25x |
| 3 | SOL/USD | 86.569 | 60.36 | +0.13% | 7.53x |
| 4 | PEPE/USD | 85.569 | 4.16e-06 | -0.33% | 1.34x |
| 5 | XMR/USD | 84.733 | 375.83 | +0.58% | 0.78x |
| 6 | WLD/USD | 81.873 | 0.2552 | -0.39% | 0.46x |
| 7 | XRP/USD | 79.760 | 0.79784 | +0.03% | 0.69x |
| 8 | XBT/USD | 78.932 | 47263.2 | -0.18% | 1.06x |
| 9 | XDG/USD | 76.072 | 0.0498271 | -0.07% | 0.80x |
| 10 | ETH/USD | 74.880 | 1559.21 | -0.24% | 0.77x |
| 11 | LTC/USD | 73.941 | 42.98 | +0.21% | 1.27x |
| 12 | SUI/USD | 71.596 | 0.6053 | -0.07% | 0.94x |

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

- Persisted scans: 4691; predictions: 46156; observations: 2834704.
- Matured sampled outcomes across 1/6/24/48h: 136294; gap abstentions: 44414. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50501541821 · **Generation:** 4691 · **Legacy run:** 50501541821
**Main quote time:** 2026-12-19T15:02:32.197796+00:00 · **Legacy report time:** 2026-12-19T15:03:06.969365+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.36 | 102.23 | +0.13% | 7.53x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 178.6666 | 92.38 | +0.11% | 0.66x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEPE/USD | 4.16e-06 | 87.34 | -0.33% | 1.34x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 375.83 | 85.44 | +0.58% | 0.78x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.03828 | 80.55 | -0.49% | 0.25x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 47263.2 | 78.60 | -0.18% | 1.06x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD ⭐ | 42.98 | 77.72 | +0.21% | 1.27x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.79784 | 76.78 | +0.03% | 0.69x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | WLD/USD | 0.2552 | 74.50 | -0.39% | 0.46x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD | 0.0498271 | 73.70 | -0.07% | 0.80x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1559.21 | 71.39 | -0.24% | 0.77x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.6053 | 70.65 | -0.07% | 0.94x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.34 | 100.00 | +0.13% | 7.53x | 40489 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 42.93 | 82.09 | +0.21% | 1.27x | 17694 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.04605 | 79.35 | +0.63% | 1.23x | 5329 | STRONG 70/100 | HIGH 68/100 | Watch |

**Same-run overlap:** SOL/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
