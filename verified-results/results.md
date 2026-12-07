# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:53:37.425697+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47793899372
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8b037d47c0776028c9019fb73102286307949cd0 (atomic ledger/results publication)
**Ledger generation:** 3373 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.84 | 102.802 | 86.751 | +5.86% | +0.21% | 3.76x | 7.7 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 320.99 | 93.177 | 96.259 | +7.63% | +0.26% | 0.56x | 7.5 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81457 | 91.671 | 95.674 | +5.90% | +0.12% | 0.54x | 1.2 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1503.77 | 88.249 | 90.718 | +5.11% | -0.40% | 0.95x | 0.1 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.691e-06 | 84.811 | 88.599 | +5.19% | -1.23% | 1.24x | 5.4 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 6 | XBT/USD | 48159.1 | 83.653 | 81.750 | +3.82% | -0.34% | 1.36x | 0.0 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XLM/USD | 0.12262 | 79.853 | 69.336 | +2.47% | +0.60% | 1.75x | 5.3 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.6016 | 78.516 | 72.068 | +2.56% | -0.13% | 1.71x | 1.7 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRX/USD | 0.266153 | 74.954 | 59.393 | +0.89% | +0.11% | 7.00x | 2.1 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | STX/USD | 0.2197 | 73.176 | 75.061 | +7.01% | -0.05% | 0.83x | 4.6 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ADA/USD | 0.132241 | 69.438 | 71.118 | +2.60% | +0.18% | 0.74x | 4.2 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0504473 | 68.023 | 75.543 | +2.96% | -0.23% | 0.36x | 0.3 | 2026-12-07T09:53:29.182499+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.259 | 320.99 | +0.26% | 0.56x |
| 2 | XRP/USD | 95.674 | 0.81457 | +0.12% | 0.54x |
| 3 | ETH/USD | 90.718 | 1503.77 | -0.40% | 0.95x |
| 4 | PEPE/USD | 88.599 | 3.691e-06 | -1.23% | 1.24x |
| 5 | VVV/USD | 86.751 | 24.84 | +0.21% | 3.76x |
| 6 | XBT/USD | 81.750 | 48159.1 | -0.34% | 1.36x |
| 7 | XDG/USD | 75.543 | 0.0504473 | -0.23% | 0.36x |
| 8 | STX/USD | 75.061 | 0.2197 | -0.05% | 0.83x |
| 9 | SUI/USD | 72.068 | 0.6016 | -0.13% | 1.71x |
| 10 | ADA/USD | 71.118 | 0.132241 | +0.18% | 0.74x |
| 11 | XLM/USD | 69.336 | 0.12262 | +0.60% | 1.75x |
| 12 | TRX/USD | 59.393 | 0.266153 | +0.11% | 7.00x |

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

- Persisted scans: 3373; predictions: 31400; observations: 2045848.
- Matured sampled outcomes across 1/6/24/48h: 89021; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47793899372 · **Generation:** 3373 · **Legacy run:** 47793899372
**Main quote time:** 2026-12-07T09:53:37.425697+00:00 · **Legacy report time:** 2026-12-07T09:54:07.959476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.84 | 102.80 | +0.21% | 3.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 320.99 | 93.18 | +0.26% | 0.56x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.81457 | 91.67 | +0.12% | 0.54x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1503.77 | 88.25 | -0.40% | 0.95x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD | 3.691e-06 | 84.81 | -1.23% | 1.24x | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing |
| 6 | XBT/USD | 48159.1 | 83.65 | -0.34% | 1.36x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | XLM/USD | 0.12262 | 79.85 | +0.60% | 1.75x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD | 0.6016 | 78.52 | -0.13% | 1.71x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | TRX/USD | 0.266153 | 74.95 | +0.11% | 7.00x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | STX/USD | 0.2197 | 73.18 | -0.05% | 0.83x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 11 | ADA/USD | 0.132241 | 69.44 | +0.18% | 0.74x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0504473 | 68.02 | -0.23% | 0.36x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.84 | 90.38 | +0.21% | 3.76x | 8761 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD | 0.00052595 | 81.50 | +1.67% | 2.19x | 7046 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
