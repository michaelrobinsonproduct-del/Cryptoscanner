# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T23:25:56.532100+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47581799428
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** be69c9b3ec7eb97cff216bfbcc95d6220180cbea (atomic ledger/results publication)
**Ledger generation:** 3176 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.203 | 107.042 | 95.693 | +7.33% | -0.73% | 3.65x | 8.6 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.114434 | 105.940 | 98.559 | +10.31% | -0.80% | 2.14x | 2.9 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 2.972e-06 | 104.925 | 98.320 | +6.87% | -0.34% | 1.83x | 3.4 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.0877 | 78.197 | 71.534 | +3.18% | -0.11% | 1.72x | 11.4 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04351 | 78.001 | 72.091 | +8.78% | -0.32% | 1.75x | 13.8 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7396 | 77.532 | 78.461 | +7.31% | -0.20% | 1.01x | 1.4 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TON/USD | 0.769 | 72.368 | 75.519 | +11.94% | +0.13% | 0.62x | 13.0 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003468 | 65.250 | 71.195 | +9.06% | -0.52% | 0.66x | 11.5 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | PIEVERSE/USD | 3.0156 | 59.516 | 68.072 | +8.86% | -0.06% | 0.17x | 18.5 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | ICP/USD | 1.527 | 47.641 | 35.571 | +0.79% | -0.59% | 3.03x | 13.1 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | SEI/USD | 0.02892 | 40.242 | 34.201 | +0.98% | -0.65% | 1.93x | 13.8 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | APT/USD | 0.3173 | 28.043 | 31.611 | +0.70% | -0.56% | 0.93x | 12.6 | 2026-12-05T23:25:49.968791+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 98.559 | 0.114434 | -0.80% | 2.14x |
| 2 | PEPE/USD | 98.320 | 2.972e-06 | -0.34% | 1.83x |
| 3 | VVV/USD | 95.693 | 23.203 | -0.73% | 3.65x |
| 4 | TRUMP/USD | 78.461 | 0.7396 | -0.20% | 1.01x |
| 5 | TON/USD | 75.519 | 0.769 | +0.13% | 0.62x |
| 6 | SKY/USD | 72.091 | 0.04351 | -0.32% | 1.75x |
| 7 | ENA/USD | 71.534 | 0.0877 | -0.11% | 1.72x |
| 8 | BILL/USD | 71.195 | 0.003468 | -0.52% | 0.66x |
| 9 | PIEVERSE/USD | 68.072 | 3.0156 | -0.06% | 0.17x |
| 10 | ICP/USD | 35.571 | 1.527 | -0.59% | 3.03x |
| 11 | SEI/USD | 34.201 | 0.02892 | -0.65% | 1.93x |
| 12 | APT/USD | 31.611 | 0.3173 | -0.56% | 0.93x |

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

- Persisted scans: 3176; predictions: 29073; observations: 1926178.
- Matured sampled outcomes across 1/6/24/48h: 81026; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 438 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47581799428 · **Generation:** 3176 · **Legacy run:** 47581799428
**Main quote time:** 2026-12-05T23:25:56.532100+00:00 · **Legacy report time:** 2026-12-05T23:26:31.044403+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.203 | 107.04 | -0.73% | 3.65x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.114434 | 105.94 | -0.80% | 2.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 2.972e-06 | 104.92 | -0.34% | 1.83x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.0877 | 78.20 | -0.11% | 1.72x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 5 | SKY/USD | 0.04351 | 78.00 | -0.32% | 1.75x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 6 | TRUMP/USD | 0.7396 | 77.53 | -0.20% | 1.01x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 7 | TON/USD | 0.769 | 72.37 | +0.13% | 0.62x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | BILL/USD | 0.003468 | 65.25 | -0.52% | 0.66x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 9 | PIEVERSE/USD | 3.0156 | 59.52 | -0.06% | 0.17x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 10 | ICP/USD | 1.527 | 47.64 | -0.59% | 3.03x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 11 | SEI/USD | 0.02892 | 40.24 | -0.65% | 1.93x | WEAK 35/100 | VERY_HIGH 72/100 | Watch |
| 12 | APT/USD | 0.3173 | 28.04 | -0.56% | 0.93x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |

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
