# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:05:05.746313+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48248174922
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77a372b0b579da66cc6d34e88ceafb3a7e3f3343 (atomic ledger/results publication)
**Ledger generation:** 3512 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1165 | 69.719 | 67.621 | +7.77% | +0.95% | 0.73x | 17.2 | 2026-12-09T07:04:59.908628+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | XBT/USD | 47635.4 | 68.198 | 58.923 | +0.72% | +0.25% | 1.80x | 2.3 | 2026-12-09T07:04:59.908628+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | APE/USD | 0.04242 | 57.603 | 56.951 | +5.34% | -1.23% | 1.68x | 26.0 | 2026-12-09T07:04:59.908628+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | SYRUP/USD | 0.07739 | 38.960 | 42.353 | +3.21% | -0.90% | 1.11x | 23.3 | 2026-12-09T07:04:59.908628+00:00 | Not calibrated | WEAK 19/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | W/USD | 0.00711 | 38.090 | 31.723 | +0.94% | -0.34% | 1.80x | 11.3 | 2026-12-09T07:04:59.908628+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 67.621 | 0.1165 | +0.95% | 0.73x |
| 2 | XBT/USD | 58.923 | 47635.4 | +0.25% | 1.80x |
| 3 | APE/USD | 56.951 | 0.04242 | -1.23% | 1.68x |
| 4 | SYRUP/USD | 42.353 | 0.07739 | -0.90% | 1.11x |
| 5 | W/USD | 31.723 | 0.00711 | -0.34% | 1.80x |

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

- Persisted scans: 3512; predictions: 32872; observations: 2128838.
- Matured sampled outcomes across 1/6/24/48h: 92980; gap abstentions: 35605. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48248174922 · **Generation:** 3512 · **Legacy run:** 48248174922
**Main quote time:** 2026-12-09T07:05:05.746313+00:00 · **Legacy report time:** 2026-12-09T07:05:34.943613+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1165 | 69.72 | +0.95% | 0.73x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 2 | XBT/USD ⭐ | 47635.4 | 68.20 | +0.25% | 1.80x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | APE/USD | 0.04242 | 57.60 | -1.23% | 1.68x | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | SYRUP/USD | 0.07739 | 38.96 | -0.90% | 1.11x | WEAK 19/100 | EXTREME 92/100 | Do nothing |
| 5 | W/USD | 0.00711 | 38.09 | -0.34% | 1.80x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47661.7 | 65.25 | +0.25% | 1.80x | 129603 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
