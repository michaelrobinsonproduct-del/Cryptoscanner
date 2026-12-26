# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T12:11:02.188567+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51945077343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 999abf8cea2c59f9ffae1ce084adb41b3549cbf5 (atomic ledger/results publication)
**Ledger generation:** 5472 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.10906 | 82.292 | 64.023 | +4.09% | +0.65% | 2.50x | 8.0 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.0915 | 73.452 | 59.542 | +3.15% | -0.22% | 3.29x | 3.3 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.02251 | 60.822 | 33.453 | +1.49% | +2.47% | 21.34x | 17.8 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00914 | 56.729 | 63.904 | +6.28% | -0.22% | 0.39x | 21.9 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | TAO/USD | 175.0915 | 51.316 | 57.375 | +0.79% | +0.08% | 0.36x | 6.2 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72818 | 51.129 | 49.543 | +3.25% | -0.20% | 1.26x | 33.8 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | VVV/USD | 32.568 | 39.917 | 35.195 | +0.38% | -0.28% | 1.61x | 4.9 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02474 | 36.764 | 37.344 | +1.52% | +0.49% | 0.70x | 12.2 | 2026-12-26T12:10:58.374051+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 64.023 | 0.10906 | +0.65% | 2.50x |
| 2 | FUN/USD | 63.904 | 0.00914 | -0.22% | 0.39x |
| 3 | CC/USD | 59.542 | 0.0915 | -0.22% | 3.29x |
| 4 | TAO/USD | 57.375 | 175.0915 | +0.08% | 0.36x |
| 5 | DGAI/USD | 49.543 | 0.72818 | -0.20% | 1.26x |
| 6 | KAS/USD | 37.344 | 0.02474 | +0.49% | 0.70x |
| 7 | VVV/USD | 35.195 | 32.568 | -0.28% | 1.61x |
| 8 | FIGHT/USD | 33.453 | 0.02251 | +2.47% | 21.34x |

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

- Persisted scans: 5472; predictions: 53022; observations: 3304425.
- Matured sampled outcomes across 1/6/24/48h: 159571; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51945077343 · **Generation:** 5472 · **Legacy run:** 51945077343
**Main quote time:** 2026-12-26T12:11:02.188567+00:00 · **Legacy report time:** 2026-12-26T12:11:27.372945+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.10906 | 82.29 | +0.65% | 2.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.0915 | 73.45 | -0.22% | 3.29x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | FIGHT/USD ⭐ | 0.02251 | 60.82 | +2.47% | 21.34x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | FUN/USD | 0.00914 | 56.73 | -0.22% | 0.39x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 5 | TAO/USD | 175.0915 | 51.32 | +0.08% | 0.36x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.72818 | 51.13 | -0.20% | 1.26x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | VVV/USD | 32.568 | 39.92 | -0.28% | 1.61x | WEAK 40/100 | HIGH 66/100 | Watch |
| 8 | KAS/USD | 0.02474 | 36.76 | +0.49% | 0.70x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108763 | 81.23 | +0.65% | 2.50x | 8070 | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 2 | FIGHT/USD ⭐ | 0.02251 | 52.03 | +2.47% | 21.34x | 2110 | STRONG 86/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CAP/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
