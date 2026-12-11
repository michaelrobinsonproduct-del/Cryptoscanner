# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T14:50:44.252595+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48805637387
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd3603b2908814720da416d00b0721ff325d99fa (atomic ledger/results publication)
**Ledger generation:** 3803 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 37.01 | 77.638 | 71.335 | +2.72% | +0.22% | 1.52x | 5.4 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.0982 | 76.166 | 60.264 | +1.70% | +0.22% | 2.48x | 13.2 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.118961 | 72.077 | 53.045 | +1.42% | +1.06% | 2.37x | 7.2 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PONS/USD | 0.1159 | 64.592 | 63.939 | +9.75% | -1.78% | 1.96x | 26.0 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | SENT/USD | 0.025026 | 64.516 | 72.105 | +7.82% | -0.71% | 0.59x | 7.6 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | ENA/USD | 0.095 | 62.885 | 51.550 | +2.26% | -0.73% | 3.88x | 10.5 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.321 | 59.338 | 72.330 | +5.63% | -1.23% | 0.32x | 15.6 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | POL/USD | 0.06177 | 49.103 | 35.878 | +1.05% | -0.36% | 2.77x | 8.1 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5452 | 42.894 | 44.900 | +2.27% | -0.47% | 1.04x | 9.2 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | PAXG/USD | 3678.99 | 39.165 | 40.776 | +0.83% | -0.32% | 1.00x | 3.6 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.6516 | 38.631 | 37.868 | +0.40% | -0.12% | 1.14x | 2.6 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3692.1 | 30.257 | 40.377 | +0.96% | -0.33% | 0.15x | 1.6 | 2026-12-11T14:50:37.252879+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 72.330 | 0.321 | -1.23% | 0.32x |
| 2 | SENT/USD | 72.105 | 0.025026 | -0.71% | 0.59x |
| 3 | LTC/USD | 71.335 | 37.01 | +0.22% | 1.52x |
| 4 | PONS/USD | 63.939 | 0.1159 | -1.78% | 1.96x |
| 5 | ALGO/USD | 60.264 | 0.0982 | +0.22% | 2.48x |
| 6 | XLM/USD | 53.045 | 0.118961 | +1.06% | 2.37x |
| 7 | ENA/USD | 51.550 | 0.095 | -0.73% | 3.88x |
| 8 | DOT/USD | 44.900 | 0.5452 | -0.47% | 1.04x |
| 9 | PAXG/USD | 40.776 | 3678.99 | -0.32% | 1.00x |
| 10 | XAUT/USD | 40.377 | 3692.1 | -0.33% | 0.15x |
| 11 | AUD/USD | 37.868 | 0.6516 | -0.12% | 1.14x |
| 12 | POL/USD | 35.878 | 0.06177 | -0.36% | 2.77x |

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

- Persisted scans: 3803; predictions: 35887; observations: 2301943.
- Matured sampled outcomes across 1/6/24/48h: 102691; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48805637387 · **Generation:** 3803 · **Legacy run:** 48805637387
**Main quote time:** 2026-12-11T14:50:44.252595+00:00 · **Legacy report time:** 2026-12-11T14:51:36.068053+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 37.01 | 77.64 | +0.22% | 1.52x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.0982 | 76.17 | +0.22% | 2.48x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | XLM/USD | 0.118961 | 72.08 | +1.06% | 2.37x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD | 0.1159 | 64.59 | -1.78% | 1.96x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | SENT/USD | 0.025026 | 64.52 | -0.71% | 0.59x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 6 | ENA/USD | 0.095 | 62.88 | -0.73% | 3.88x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 7 | GRASS/USD | 0.321 | 59.34 | -1.23% | 0.32x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 8 | POL/USD | 0.06177 | 49.10 | -0.36% | 2.77x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD | 0.5452 | 42.89 | -0.47% | 1.04x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | PAXG/USD | 3678.99 | 39.17 | -0.32% | 1.00x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 11 | AUD/USD | 0.6516 | 38.63 | -0.12% | 1.14x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | XAUT/USD | 3692.1 | 30.26 | -0.33% | 0.15x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 37.05 | 77.90 | +0.22% | 1.52x | 15720 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09849 | 72.42 | +0.22% | 2.48x | 16222 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
