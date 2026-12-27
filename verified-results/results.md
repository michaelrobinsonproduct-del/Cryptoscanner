# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T17:46:12.692717+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52146496237
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fba353f04e335a82a460d583451fd423dee78fdf (atomic ledger/results publication)
**Ledger generation:** 5593 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003423 | 101.096 | 75.337 | +9.40% | +2.15% | 4.11x | 11.7 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | STRONG 100/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03999 | 83.977 | 71.132 | +4.30% | +0.66% | 1.96x | 2.5 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 814 | 77.389 | 60.278 | +1.29% | +0.42% | 27.48x | 7.5 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 395.43 | 69.530 | 59.913 | +1.62% | +0.74% | 1.59x | 12.9 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49953.3 | 68.787 | 64.293 | +1.33% | +0.15% | 1.37x | 0.0 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.7131 | 65.635 | 64.895 | +3.48% | +0.22% | 0.96x | 5.5 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.73 | 64.147 | 49.219 | +0.35% | -0.01% | 3.10x | 1.4 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1598.1 | 63.636 | 63.831 | +1.27% | +0.10% | 0.93x | 0.1 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5786 | 60.623 | 46.234 | +0.76% | -0.12% | 11.15x | 6.3 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 60.63 | 60.062 | 62.470 | +1.18% | +0.13% | 0.69x | 1.6 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 42.51 | 58.122 | 50.418 | +0.78% | -0.14% | 1.84x | 2.4 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CC/USD | 0.09103 | 53.744 | 38.799 | +0.83% | -0.01% | 2.63x | 2.2 | 2026-12-27T17:46:06.671217+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 75.337 | 0.003423 | +2.15% | 4.11x |
| 2 | NIGHT/USD | 71.132 | 0.03999 | +0.66% | 1.96x |
| 3 | DGAI/USD | 64.895 | 0.7131 | +0.22% | 0.96x |
| 4 | XBT/USD | 64.293 | 49953.3 | +0.15% | 1.37x |
| 5 | ETH/USD | 63.831 | 1598.1 | +0.10% | 0.93x |
| 6 | SOL/USD | 62.470 | 60.63 | +0.13% | 0.69x |
| 7 | ZEC/USD | 60.278 | 814 | +0.42% | 27.48x |
| 8 | XMR/USD | 59.913 | 395.43 | +0.74% | 1.59x |
| 9 | LTC/USD | 50.418 | 42.51 | -0.14% | 1.84x |
| 10 | HYPE/USD | 49.219 | 69.73 | -0.01% | 3.10x |
| 11 | UNI/USD | 46.234 | 4.5786 | -0.12% | 11.15x |
| 12 | CC/USD | 38.799 | 0.09103 | -0.01% | 2.63x |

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

- Persisted scans: 5593; predictions: 53988; observations: 3377467.
- Matured sampled outcomes across 1/6/24/48h: 163757; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52146496237 · **Generation:** 5593 · **Legacy run:** 52146496237
**Main quote time:** 2026-12-27T17:46:12.692717+00:00 · **Legacy report time:** 2026-12-27T17:46:34.157245+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003423 | 101.10 | +2.15% | 4.11x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03999 | 83.98 | +0.66% | 1.96x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 814 | 77.39 | +0.42% | 27.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 395.43 | 69.53 | +0.74% | 1.59x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 49953.3 | 68.79 | +0.15% | 1.37x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.7131 | 65.64 | +0.22% | 0.96x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD | 69.73 | 64.15 | -0.01% | 3.10x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1598.1 | 63.64 | +0.10% | 0.93x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 4.5786 | 60.62 | -0.12% | 11.15x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 60.63 | 60.06 | +0.13% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 42.51 | 58.12 | -0.14% | 1.84x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 12 | CC/USD | 0.09103 | 53.74 | -0.01% | 2.63x | MODERATE 57/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.00343 | 88.17 | +2.15% | 4.11x | 3585 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03994 | 88.12 | +0.66% | 1.96x | 26186 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD | 1.3728 | 77.24 | +4.35% | 1.06x | 2353 | MODERATE 64/100 | EXTREME 89/100 | Do nothing |
| 4 | XBT/USD ⭐ | 49951.6 | 69.82 | +0.15% | 1.37x | 114275 | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 814 | 65.18 | +0.42% | 27.48x | 14538 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD ⭐ | 395.04 | 59.87 | +0.74% | 1.59x | 9190 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, NIGHT/USD, ZEC/USD, XMR/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
