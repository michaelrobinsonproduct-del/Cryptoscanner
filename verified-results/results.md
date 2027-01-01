# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T06:31:59.306814+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53100257715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae3f7b59ca092e8c0d1b15abd70910426db06c2e (atomic ledger/results publication)
**Ledger generation:** 6125 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ACU/USD | 0.1183 | 102.719 | 68.094 | +7.16% | +3.93% | 6.61x | 16.9 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5719 | 92.211 | 73.576 | +2.99% | +0.87% | 2.43x | 4.7 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04292 | 87.613 | 89.020 | +5.79% | +0.70% | 0.51x | 2.3 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07953 | 82.787 | 67.257 | +3.10% | +2.00% | 1.55x | 18.9 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 1019.66 | 77.858 | 59.637 | +0.84% | +0.64% | 3.34x | 2.5 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | MON/USD | 0.0092 | 75.912 | 76.428 | +6.24% | -0.22% | 1.06x | 10.9 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74148 | 72.744 | 57.298 | +0.37% | +0.09% | 3.46x | 0.5 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5512 | 72.319 | 55.863 | +0.38% | +0.29% | 7.48x | 3.6 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | VVV/USD | 35.461 | 69.364 | 66.216 | +2.08% | -0.11% | 1.37x | 5.9 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DRIFT/USD | 0.00659 | 69.131 | 70.941 | +10.18% | +1.18% | 0.23x | 10.6 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0463151 | 67.644 | 50.219 | +0.54% | +0.49% | 8.29x | 0.0 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | UNI/USD | 4.8342 | 64.728 | 47.562 | +0.90% | +0.43% | 13.12x | 3.9 | 2027-01-01T06:31:53.640583+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.020 | 0.04292 | +0.70% | 0.51x |
| 2 | MON/USD | 76.428 | 0.0092 | -0.22% | 1.06x |
| 3 | NEAR/USD | 73.576 | 2.5719 | +0.87% | 2.43x |
| 4 | DRIFT/USD | 70.941 | 0.00659 | +1.18% | 0.23x |
| 5 | ACU/USD | 68.094 | 0.1183 | +3.93% | 6.61x |
| 6 | STRK/USD | 67.257 | 0.07953 | +2.00% | 1.55x |
| 7 | VVV/USD | 66.216 | 35.461 | -0.11% | 1.37x |
| 8 | ZEC/USD | 59.637 | 1019.66 | +0.64% | 3.34x |
| 9 | XRP/USD | 57.298 | 0.74148 | +0.09% | 3.46x |
| 10 | SUI/USD | 55.863 | 0.5512 | +0.29% | 7.48x |
| 11 | XDG/USD | 50.219 | 0.0463151 | +0.49% | 8.29x |
| 12 | UNI/USD | 47.562 | 4.8342 | +0.43% | 13.12x |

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

- Persisted scans: 6125; predictions: 59391; observations: 3699193.
- Matured sampled outcomes across 1/6/24/48h: 184157; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1384 (sampled only; not a success-rate estimate).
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

**Writer:** 53100257715 · **Generation:** 6125 · **Legacy run:** 53100257715
**Main quote time:** 2027-01-01T06:31:59.306814+00:00 · **Legacy report time:** 2027-01-01T06:32:49.201780+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1183 | 102.72 | +3.93% | 6.61x | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5719 | 92.21 | +0.87% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04292 | 87.61 | +0.70% | 0.51x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD ⭐ | 0.07953 | 82.79 | +2.00% | 1.55x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 5 | ZEC/USD | 1019.66 | 77.86 | +0.64% | 3.34x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD | 0.0092 | 75.91 | -0.22% | 1.06x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 7 | XRP/USD ⭐ | 0.74148 | 72.74 | +0.09% | 3.46x | STRONG 91/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5512 | 72.32 | +0.29% | 7.48x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | VVV/USD | 35.461 | 69.36 | -0.11% | 1.37x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | DRIFT/USD | 0.00659 | 69.13 | +1.18% | 0.23x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 11 | XDG/USD | 0.0463151 | 67.64 | +0.49% | 8.29x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | UNI/USD | 4.8342 | 64.73 | +0.43% | 13.12x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1207 | 86.94 | +3.93% | 6.61x | 4937 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.573 | 84.26 | +0.87% | 2.43x | 20114 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.07953 | 82.39 | +2.00% | 1.55x | 13377 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.74272 | 66.14 | +0.09% | 3.46x | 25027 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ACU/USD, NEAR/USD, STRK/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
