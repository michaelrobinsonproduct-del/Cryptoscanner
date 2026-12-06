# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:06:47.883512+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47621032436
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7980a43f2f61ae8b5cf61bbb8ae0210a0b7a8922 (atomic ledger/results publication)
**Ledger generation:** 3211 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.148e-06 | 94.209 | 78.094 | +4.72% | +0.22% | 3.18x | 12.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PEAQ/USD | 0.02034 | 86.812 | 68.612 | +7.79% | +0.64% | 8.33x | 14.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | XMR/USD | 260 | 84.730 | 83.914 | +5.04% | -0.18% | 1.17x | 12.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1387.37 | 77.668 | 86.103 | +4.48% | -0.15% | 0.23x | 0.5 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TAO/USD | 147.1642 | 75.731 | 65.603 | +2.11% | +0.10% | 1.96x | 8.3 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BCH/USD | 165.39 | 70.436 | 73.882 | +4.77% | +0.57% | 0.37x | 9.1 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 58.37 | 69.899 | 76.672 | +3.22% | -0.32% | 0.48x | 1.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0456301 | 67.006 | 72.597 | +2.56% | -0.19% | 0.54x | 0.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 32.8 | 65.838 | 65.634 | +1.74% | -0.03% | 1.04x | 3.0 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | UNI/USD | 3.8124 | 65.504 | 65.277 | +1.81% | +0.15% | 0.95x | 4.7 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.258058 | 65.439 | 58.322 | +1.31% | +0.09% | 1.67x | 1.2 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5635 | 60.467 | 57.233 | +0.45% | -0.39% | 1.52x | 1.8 | 2026-12-06T07:06:41.710566+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.103 | 1387.37 | -0.15% | 0.23x |
| 2 | XMR/USD | 83.914 | 260 | -0.18% | 1.17x |
| 3 | PEPE/USD | 78.094 | 3.148e-06 | +0.22% | 3.18x |
| 4 | SOL/USD | 76.672 | 58.37 | -0.32% | 0.48x |
| 5 | BCH/USD | 73.882 | 165.39 | +0.57% | 0.37x |
| 6 | XDG/USD | 72.597 | 0.0456301 | -0.19% | 0.54x |
| 7 | PEAQ/USD | 68.612 | 0.02034 | +0.64% | 8.33x |
| 8 | LTC/USD | 65.634 | 32.8 | -0.03% | 1.04x |
| 9 | TAO/USD | 65.603 | 147.1642 | +0.10% | 1.96x |
| 10 | UNI/USD | 65.277 | 3.8124 | +0.15% | 0.95x |
| 11 | TRX/USD | 58.322 | 0.258058 | +0.09% | 1.67x |
| 12 | SUI/USD | 57.233 | 0.5635 | -0.39% | 1.52x |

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

- Persisted scans: 3211; predictions: 29493; observations: 1947423.
- Matured sampled outcomes across 1/6/24/48h: 82610; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 495 (sampled only; not a success-rate estimate).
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

**Writer:** 47621032436 · **Generation:** 3211 · **Legacy run:** 47621032436
**Main quote time:** 2026-12-06T07:06:47.883512+00:00 · **Legacy report time:** 2026-12-06T07:07:22.347044+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.148e-06 | 94.21 | +0.22% | 3.18x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEAQ/USD ⭐ | 0.02034 | 86.81 | +0.64% | 8.33x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 3 | XMR/USD | 260 | 84.73 | -0.18% | 1.17x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1387.37 | 77.67 | -0.15% | 0.23x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | TAO/USD | 147.1642 | 75.73 | +0.10% | 1.96x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | BCH/USD | 165.39 | 70.44 | +0.57% | 0.37x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 58.37 | 69.90 | -0.32% | 0.48x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | XDG/USD | 0.0456301 | 67.01 | -0.19% | 0.54x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 32.8 | 65.84 | -0.03% | 1.04x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | UNI/USD | 3.8124 | 65.50 | +0.15% | 0.95x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.258058 | 65.44 | +0.09% | 1.67x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5635 | 60.47 | -0.39% | 1.52x | MODERATE 50/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.139e-06 | 93.90 | +0.22% | 3.18x | 10302 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEAQ/USD ⭐ | 0.02034 | 80.49 | +0.64% | 8.33x | 4968 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEPE/USD, PEAQ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
