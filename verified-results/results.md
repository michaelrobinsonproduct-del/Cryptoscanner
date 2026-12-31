# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T08:44:26.401430+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52932642075
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 35afc5e6af519d737bd9370153221bdb0da79dee (atomic ledger/results publication)
**Ledger generation:** 6034 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08132 | 109.858 | 95.680 | +10.50% | +0.04% | 2.40x | 8.6 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 69.58 | 103.559 | 89.637 | +5.15% | -0.22% | 6.11x | 2.9 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.10504 | 94.128 | 99.524 | +7.92% | -1.94% | 1.43x | 1.0 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | ATOM/USD | 1.0102 | 92.724 | 70.876 | +10.31% | +1.37% | 3.59x | 11.9 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 1047.12 | 89.092 | 97.373 | +7.58% | -0.22% | 0.28x | 5.3 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1636.22 | 86.428 | 72.616 | +2.61% | -0.24% | 3.24x | 1.3 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003599 | 86.412 | 70.439 | +3.36% | +0.19% | 4.75x | 8.3 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DASH/USD | 36.042 | 79.943 | 84.920 | +5.34% | -1.27% | 1.14x | 13.6 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | LTC/USD | 41.65 | 79.217 | 78.570 | +3.71% | +0.12% | 1.00x | 4.8 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | UNI/USD | 4.9287 | 66.964 | 51.741 | +0.34% | +0.04% | 6.19x | 5.9 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 51020.1 | 63.944 | 70.022 | +2.15% | -0.23% | 0.51x | 0.0 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5668 | 60.420 | 68.486 | +2.05% | -0.18% | 0.28x | 1.8 | 2026-12-31T08:44:20.541737+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.524 | 0.10504 | -1.94% | 1.43x |
| 2 | ZEC/USD | 97.373 | 1047.12 | -0.22% | 0.28x |
| 3 | STRK/USD | 95.680 | 0.08132 | +0.04% | 2.40x |
| 4 | HYPE/USD | 89.637 | 69.58 | -0.22% | 6.11x |
| 5 | DASH/USD | 84.920 | 36.042 | -1.27% | 1.14x |
| 6 | LTC/USD | 78.570 | 41.65 | +0.12% | 1.00x |
| 7 | ETH/USD | 72.616 | 1636.22 | -0.24% | 3.24x |
| 8 | ATOM/USD | 70.876 | 1.0102 | +1.37% | 3.59x |
| 9 | PUMP/USD | 70.439 | 0.003599 | +0.19% | 4.75x |
| 10 | XBT/USD | 70.022 | 51020.1 | -0.23% | 0.51x |
| 11 | SUI/USD | 68.486 | 0.5668 | -0.18% | 0.28x |
| 12 | UNI/USD | 51.741 | 4.9287 | +0.04% | 6.19x |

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

- Persisted scans: 6034; predictions: 58428; observations: 3644112.
- Matured sampled outcomes across 1/6/24/48h: 179388; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1228 (sampled only; not a success-rate estimate).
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

**Writer:** 52932642075 · **Generation:** 6034 · **Legacy run:** 52932642075
**Main quote time:** 2026-12-31T08:44:26.401430+00:00 · **Legacy report time:** 2026-12-31T08:45:15.932500+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08132 | 109.86 | +0.04% | 2.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 69.58 | 103.56 | -0.22% | 6.11x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.10504 | 94.13 | -1.94% | 1.43x | MODERATE 67/100 | HIGH 65/100 | Do nothing |
| 4 | ATOM/USD | 1.0102 | 92.72 | +1.37% | 3.59x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 5 | ZEC/USD | 1047.12 | 89.09 | -0.22% | 0.28x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1636.22 | 86.43 | -0.24% | 3.24x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.003599 | 86.41 | +0.19% | 4.75x | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | DASH/USD | 36.042 | 79.94 | -1.27% | 1.14x | MODERATE 45/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | LTC/USD | 41.65 | 79.22 | +0.12% | 1.00x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | UNI/USD | 4.9287 | 66.96 | +0.04% | 6.19x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 51020.1 | 63.94 | -0.23% | 0.51x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.5668 | 60.42 | -0.18% | 0.28x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003599 | 92.67 | +0.08% | 4.37x | 7128 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.08101 | 90.43 | +0.35% | 2.10x | 21265 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
