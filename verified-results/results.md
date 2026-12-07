# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:44:12.807036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47844520106
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 41340fd561a9cf85e7b5bd947eedd243352c4df7 (atomic ledger/results publication)
**Ledger generation:** 3401 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.632e-06 | 80.151 | 78.160 | +3.51% | +0.22% | 1.09x | 2.8 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XMR/USD | 311.61 | 78.809 | 70.968 | +4.49% | -1.43% | 2.76x | 30.9 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | ETH/USD | 1452.74 | 76.666 | 65.749 | +1.54% | -0.82% | 3.20x | 0.1 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02442 | 74.940 | 60.690 | +4.27% | +0.12% | 2.36x | 8.2 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TRX/USD | 0.265708 | 72.451 | 58.267 | +0.72% | -0.16% | 3.54x | 3.5 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78138 | 71.217 | 64.932 | +1.58% | -0.68% | 1.97x | 2.3 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 46531.5 | 67.361 | 55.641 | +0.31% | -0.66% | 3.17x | 3.1 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.121684 | 57.220 | 55.498 | +1.69% | -0.22% | 1.28x | 10.9 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | WEAK 34/100 | HIGH 67/100 | Do nothing | WATCH |
| 9 | DCR/USD | 9.497 | 50.650 | 36.753 | +1.06% | -0.22% | 7.29x | 3.2 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | A/USD | 0.05544 | 47.719 | 59.864 | +6.64% | -0.77% | 0.17x | 32.4 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | BCH/USD | 184.22 | 39.258 | 51.254 | +2.12% | -0.78% | 0.19x | 7.6 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | MON/USD | 0.00753 | 38.763 | 35.649 | +1.21% | +0.13% | 1.24x | 13.4 | 2026-12-07T14:44:04.294987+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 78.160 | 3.632e-06 | +0.22% | 1.09x |
| 2 | XMR/USD | 70.968 | 311.61 | -1.43% | 2.76x |
| 3 | ETH/USD | 65.749 | 1452.74 | -0.82% | 3.20x |
| 4 | XRP/USD | 64.932 | 0.78138 | -0.68% | 1.97x |
| 5 | XPL/USD | 60.690 | 0.02442 | +0.12% | 2.36x |
| 6 | A/USD | 59.864 | 0.05544 | -0.77% | 0.17x |
| 7 | TRX/USD | 58.267 | 0.265708 | -0.16% | 3.54x |
| 8 | XBT/USD | 55.641 | 46531.5 | -0.66% | 3.17x |
| 9 | XLM/USD | 55.498 | 0.121684 | -0.22% | 1.28x |
| 10 | BCH/USD | 51.254 | 184.22 | -0.78% | 0.19x |
| 11 | DCR/USD | 36.753 | 9.497 | -0.22% | 7.29x |
| 12 | MON/USD | 35.649 | 0.00753 | +0.13% | 1.24x |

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

- Persisted scans: 3401; predictions: 31736; observations: 2062872.
- Matured sampled outcomes across 1/6/24/48h: 90349; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47844520106 · **Generation:** 3401 · **Legacy run:** 47844520106
**Main quote time:** 2026-12-07T14:44:12.807036+00:00 · **Legacy report time:** 2026-12-07T14:44:44.558166+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.632e-06 | 80.15 | +0.22% | 1.09x | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD | 311.61 | 78.81 | -1.43% | 2.76x | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | ETH/USD | 1452.74 | 76.67 | -0.82% | 3.20x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | XPL/USD ⭐ | 0.02442 | 74.94 | +0.12% | 2.36x | STRONG 92/100 | HIGH 60/100 | Watch |
| 5 | TRX/USD | 0.265708 | 72.45 | -0.16% | 3.54x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78138 | 71.22 | -0.68% | 1.97x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 46531.5 | 67.36 | -0.66% | 3.17x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.121684 | 57.22 | -0.22% | 1.28x | WEAK 34/100 | HIGH 67/100 | Do nothing |
| 9 | DCR/USD | 9.497 | 50.65 | -0.22% | 7.29x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | A/USD | 0.05544 | 47.72 | -0.77% | 0.17x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 11 | BCH/USD | 184.22 | 39.26 | -0.78% | 0.19x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | MON/USD | 0.00753 | 38.76 | +0.13% | 1.24x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.626e-06 | 87.52 | +0.22% | 1.09x | 9739 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | ZBCN/USD | 0.001422 | 83.73 | +2.67% | 39.15x | 4722 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 3 | XPL/USD ⭐ | 0.02436 | 78.76 | +0.12% | 2.36x | 6259 | STRONG 94/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PEPE/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
