# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T22:33:02.182815+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51856505977
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25089612ac50f0c3a05afb8a99c530006009688c (atomic ledger/results publication)
**Ledger generation:** 5417 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 412.05 | 95.722 | 95.502 | +7.26% | -0.93% | 1.49x | 9.0 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RAY/USD | 1.382 | 86.901 | 72.987 | +7.97% | -0.22% | 2.99x | 7.2 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70791 | 79.661 | 81.510 | +7.55% | -0.20% | 0.91x | 13.7 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.1295 | 76.841 | 66.965 | +9.21% | -1.02% | 3.35x | 27.0 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | CC/USD | 0.08689 | 75.709 | 75.514 | +5.32% | +0.15% | 0.94x | 1.1 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 49901 | 73.856 | 65.209 | +1.46% | -0.57% | 2.15x | 0.0 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CAP/USD | 0.106021 | 73.634 | 81.089 | +10.61% | +0.17% | 0.17x | 3.8 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0503233 | 69.599 | 56.173 | +0.30% | -0.31% | 3.34x | 1.8 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 61.43 | 66.365 | 56.931 | +0.39% | -0.47% | 2.18x | 1.6 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.0376 | 66.127 | 61.854 | +3.55% | -0.19% | 1.52x | 2.7 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5869 | 66.094 | 53.813 | +0.62% | -0.54% | 5.26x | 3.4 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1592.14 | 62.920 | 68.386 | +2.03% | -0.74% | 0.82x | 1.7 | 2026-12-25T22:32:55.823645+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.502 | 412.05 | -0.93% | 1.49x |
| 2 | DGAI/USD | 81.510 | 0.70791 | -0.20% | 0.91x |
| 3 | CAP/USD | 81.089 | 0.106021 | +0.17% | 0.17x |
| 4 | CC/USD | 75.514 | 0.08689 | +0.15% | 0.94x |
| 5 | RAY/USD | 72.987 | 1.382 | -0.22% | 2.99x |
| 6 | ETH/USD | 68.386 | 1592.14 | -0.74% | 0.82x |
| 7 | USELESS/USD | 66.965 | 0.1295 | -1.02% | 3.35x |
| 8 | XBT/USD | 65.209 | 49901 | -0.57% | 2.15x |
| 9 | NIGHT/USD | 61.854 | 0.0376 | -0.19% | 1.52x |
| 10 | SOL/USD | 56.931 | 61.43 | -0.47% | 2.18x |
| 11 | XDG/USD | 56.173 | 0.0503233 | -0.31% | 3.34x |
| 12 | SUI/USD | 53.813 | 0.5869 | -0.54% | 5.26x |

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

- Persisted scans: 5417; predictions: 52675; observations: 3271261.
- Matured sampled outcomes across 1/6/24/48h: 157304; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51856505977 · **Generation:** 5417 · **Legacy run:** 51856505977
**Main quote time:** 2026-12-25T22:33:02.182815+00:00 · **Legacy report time:** 2026-12-25T22:33:31.857123+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 412.05 | 95.72 | -0.93% | 1.49x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | RAY/USD | 1.382 | 86.90 | -0.22% | 2.99x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 3 | DGAI/USD | 0.70791 | 79.66 | -0.20% | 0.91x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 4 | USELESS/USD | 0.1295 | 76.84 | -1.02% | 3.35x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 5 | CC/USD | 0.08689 | 75.71 | +0.15% | 0.94x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 49901 | 73.86 | -0.57% | 2.15x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | CAP/USD | 0.106021 | 73.63 | +0.17% | 0.17x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0503233 | 69.60 | -0.31% | 3.34x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 61.43 | 66.37 | -0.47% | 2.18x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | NIGHT/USD | 0.0376 | 66.13 | -0.19% | 1.52x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.5869 | 66.09 | -0.54% | 5.26x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1592.14 | 62.92 | -0.74% | 0.82x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD | 2.666 | 67.04 | +0.19% | 1.59x | 3537 | MODERATE 64/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
