# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:14:23.893644+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48249615554
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb4823e683398f6a564e5b3b1bb37e7f1af73185 (atomic ledger/results publication)
**Ledger generation:** 3513 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48204.6 | 88.671 | 66.427 | +1.93% | +1.45% | 7.47x | 4.1 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 59.93 | 81.199 | 59.696 | +1.03% | +1.30% | 7.13x | 5.0 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.79525 | 81.032 | 60.166 | +0.85% | +1.35% | 2.41x | 1.6 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 60.25 | 79.760 | 60.026 | +0.96% | +1.53% | 2.21x | 3.3 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | USELESS/USD | 0.08536 | 76.348 | 65.227 | +7.75% | +1.54% | 1.34x | 31.8 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | APE/USD | 0.0423 | 75.829 | 63.108 | +5.04% | +0.75% | 1.90x | 9.4 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.0487049 | 72.638 | 50.420 | +0.37% | +1.44% | 12.68x | 2.0 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | PEPE/USD | 3.717e-06 | 70.412 | 46.401 | +0.49% | +1.80% | 7.56x | 5.4 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PONS/USD | 0.1181 | 69.164 | 59.288 | +9.25% | +1.89% | 1.04x | 33.9 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.128706 | 67.070 | 55.113 | +0.93% | +1.28% | 1.56x | 7.2 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 449.54 | 60.127 | 39.402 | +0.81% | +1.14% | 4.58x | 5.3 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 12 | FIL/USD | 0.3936 | 51.006 | 30.210 | +0.36% | +1.16% | 3.80x | 7.6 | 2026-12-09T07:14:15.590949+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 66.427 | 48204.6 | +1.45% | 7.47x |
| 2 | USELESS/USD | 65.227 | 0.08536 | +1.54% | 1.34x |
| 3 | APE/USD | 63.108 | 0.0423 | +0.75% | 1.90x |
| 4 | XRP/USD | 60.166 | 0.79525 | +1.35% | 2.41x |
| 5 | SOL/USD | 60.026 | 60.25 | +1.53% | 2.21x |
| 6 | HYPE/USD | 59.696 | 59.93 | +1.30% | 7.13x |
| 7 | PONS/USD | 59.288 | 0.1181 | +1.89% | 1.04x |
| 8 | ADA/USD | 55.113 | 0.128706 | +1.28% | 1.56x |
| 9 | XDG/USD | 50.420 | 0.0487049 | +1.44% | 12.68x |
| 10 | PEPE/USD | 46.401 | 3.717e-06 | +1.80% | 7.56x |
| 11 | BNB/USD | 39.402 | 449.54 | +1.14% | 4.58x |
| 12 | FIL/USD | 30.210 | 0.3936 | +1.16% | 3.80x |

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

- Persisted scans: 3513; predictions: 32884; observations: 2129434.
- Matured sampled outcomes across 1/6/24/48h: 92999; gap abstentions: 35617. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48249615554 · **Generation:** 3513 · **Legacy run:** 48249615554
**Main quote time:** 2026-12-09T07:14:23.893644+00:00 · **Legacy report time:** 2026-12-09T07:14:56.461485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48204.6 | 88.67 | +1.45% | 7.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.93 | 81.20 | +1.30% | 7.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.79525 | 81.03 | +1.35% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.25 | 79.76 | +1.53% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | USELESS/USD ⭐ | 0.08536 | 76.35 | +1.54% | 1.34x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 6 | APE/USD ⭐ | 0.0423 | 75.83 | +0.75% | 1.90x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 7 | XDG/USD | 0.0487049 | 72.64 | +1.44% | 12.68x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD | 3.717e-06 | 70.41 | +1.80% | 7.56x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 9 | PONS/USD ⭐ | 0.1181 | 69.16 | +1.89% | 1.04x | STRONG 70/100 | EXTREME 86/100 | Do nothing |
| 10 | ADA/USD | 0.128706 | 67.07 | +1.28% | 1.56x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 449.54 | 60.13 | +1.14% | 4.58x | STRONG 85/100 | HIGH 60/100 | Watch |
| 12 | FIL/USD | 0.3936 | 51.01 | +1.16% | 3.80x | STRONG 81/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48134.3 | 85.63 | +1.45% | 7.47x | 131960 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.08536 | 78.53 | +1.54% | 1.34x | 2504 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | APE/USD ⭐ | 0.0423 | 78.21 | +0.75% | 1.90x | 7042 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.96 | 73.51 | +1.30% | 7.13x | 12557 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1181 | 72.55 | +1.89% | 1.04x | 2158 | STRONG 76/100 | VERY_HIGH 80/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79531 | 70.79 | +1.35% | 2.41x | 27551 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 60.26 | 69.76 | +1.53% | 2.21x | 39936 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SYRUP/USD | 0.0785 | 68.80 | +1.27% | 1.19x | 1840 | MODERATE 59/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** XBT/USD, HYPE/USD, XRP/USD, SOL/USD, USELESS/USD, APE/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
