# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T13:53:25.437292+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47834794439
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b348f31a43fc5409c411a64272e11a9528276151 (atomic ledger/results publication)
**Ledger generation:** 3396 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 312.46 | 75.417 | 82.473 | +4.77% | -1.83% | 1.21x | 11.9 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 2 | A/USD | 0.05592 | 69.532 | 53.726 | +7.56% | +0.16% | 14.70x | 44.5 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | MODERATE 65/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | BCH/USD | 184.49 | 66.540 | 51.134 | +2.27% | +0.08% | 6.48x | 10.3 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1454.39 | 65.944 | 66.556 | +1.66% | -0.11% | 1.00x | 0.1 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.7845 | 65.882 | 68.860 | +1.99% | -0.38% | 0.89x | 0.1 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.614e-06 | 65.194 | 74.562 | +2.99% | -0.28% | 0.20x | 2.8 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122928 | 58.894 | 65.399 | +2.73% | -0.13% | 0.42x | 8.1 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DCR/USD | 9.524 | 53.731 | 38.258 | +1.35% | +0.09% | 3.38x | 4.2 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XBT/USD | 46581.8 | 53.084 | 57.947 | +0.42% | +0.07% | 0.48x | 0.0 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.12971 | 51.971 | 56.640 | +0.64% | +0.15% | 0.46x | 5.6 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.265484 | 50.767 | 57.671 | +0.63% | -0.07% | 0.35x | 2.6 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | STX/USD | 0.2138 | 49.360 | 56.503 | +4.14% | +0.05% | 0.26x | 9.4 | 2026-12-07T13:53:19.114393+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 82.473 | 312.46 | -1.83% | 1.21x |
| 2 | PEPE/USD | 74.562 | 3.614e-06 | -0.28% | 0.20x |
| 3 | XRP/USD | 68.860 | 0.7845 | -0.38% | 0.89x |
| 4 | ETH/USD | 66.556 | 1454.39 | -0.11% | 1.00x |
| 5 | XLM/USD | 65.399 | 0.122928 | -0.13% | 0.42x |
| 6 | XBT/USD | 57.947 | 46581.8 | +0.07% | 0.48x |
| 7 | TRX/USD | 57.671 | 0.265484 | -0.07% | 0.35x |
| 8 | ADA/USD | 56.640 | 0.12971 | +0.15% | 0.46x |
| 9 | STX/USD | 56.503 | 0.2138 | +0.05% | 0.26x |
| 10 | A/USD | 53.726 | 0.05592 | +0.16% | 14.70x |
| 11 | BCH/USD | 51.134 | 184.49 | +0.08% | 6.48x |
| 12 | DCR/USD | 38.258 | 9.524 | +0.09% | 3.38x |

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

- Persisted scans: 3396; predictions: 31676; observations: 2059832.
- Matured sampled outcomes across 1/6/24/48h: 90106; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47834794439 · **Generation:** 3396 · **Legacy run:** 47834794439
**Main quote time:** 2026-12-07T13:53:25.437292+00:00 · **Legacy report time:** 2026-12-07T13:54:00.030069+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 312.46 | 75.42 | -1.83% | 1.21x | WEAK 43/100 | VERY_HIGH 78/100 | Do nothing |
| 2 | A/USD ⭐ | 0.05592 | 69.53 | +0.16% | 14.70x | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 3 | BCH/USD ⭐ | 184.49 | 66.54 | +0.08% | 6.48x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1454.39 | 65.94 | -0.11% | 1.00x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.7845 | 65.88 | -0.38% | 0.89x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | PEPE/USD | 3.614e-06 | 65.19 | -0.28% | 0.20x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | XLM/USD | 0.122928 | 58.89 | -0.13% | 0.42x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DCR/USD | 9.524 | 53.73 | +0.09% | 3.38x | STRONG 72/100 | HIGH 67/100 | Watch |
| 9 | XBT/USD | 46581.8 | 53.08 | +0.07% | 0.48x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.12971 | 51.97 | +0.15% | 0.46x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.265484 | 50.77 | -0.07% | 0.35x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | STX/USD | 0.2138 | 49.36 | +0.05% | 0.26x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD | 0.003394 | 82.30 | +0.06% | 1.43x | 2949 | STRONG 76/100 | HIGH 60/100 | Watch |
| 2 | A/USD ⭐ | 0.05615 | 65.25 | +0.16% | 14.70x | 981 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | BCH/USD ⭐ | 184.49 | 64.65 | +0.08% | 6.48x | 3904 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** A/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
