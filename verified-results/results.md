# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:17:36.735593+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49394452719
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cbd04730f06279dac198b35d397e8704799ab23a (atomic ledger/results publication)
**Ledger generation:** 4160 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00739 | 88.026 | 72.076 | +9.32% | +1.65% | 1.77x | 27.1 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SYN/USD | 0.0697 | 85.897 | 60.090 | +6.25% | +2.16% | 4.53x | 28.7 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04041 | 66.379 | 70.888 | +5.21% | -0.76% | 0.93x | 14.9 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | XDC/USD | 0.02462 | 65.754 | 50.754 | +2.88% | +0.00% | 2.63x | 4.1 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 5 | SAPIEN/USD | 0.03814 | 62.838 | 67.779 | +6.03% | +0.10% | 0.45x | 13.1 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.85 | 57.645 | 57.940 | +0.65% | +0.32% | 0.81x | 3.2 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.27771 | 55.556 | 40.807 | +0.55% | -0.05% | 2.84x | 1.2 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.0707 | 32.604 | 37.491 | +0.81% | -0.03% | 0.53x | 7.1 | 2026-12-14T21:17:30.852925+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.076 | 0.00739 | +1.65% | 1.77x |
| 2 | STRK/USD | 70.888 | 0.04041 | -0.76% | 0.93x |
| 3 | SAPIEN/USD | 67.779 | 0.03814 | +0.10% | 0.45x |
| 4 | SYN/USD | 60.090 | 0.0697 | +2.16% | 4.53x |
| 5 | HYPE/USD | 57.940 | 61.85 | +0.32% | 0.81x |
| 6 | XDC/USD | 50.754 | 0.02462 | +0.00% | 2.63x |
| 7 | TRX/USD | 40.807 | 0.27771 | -0.05% | 2.84x |
| 8 | CC/USD | 37.491 | 0.0707 | -0.03% | 0.53x |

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

- Persisted scans: 4160; predictions: 40032; observations: 2516666.
- Matured sampled outcomes across 1/6/24/48h: 119142; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49394452719 · **Generation:** 4160 · **Legacy run:** 49394452719
**Main quote time:** 2026-12-14T21:17:36.735593+00:00 · **Legacy report time:** 2026-12-14T21:17:58.817501+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00739 | 88.03 | +1.65% | 1.77x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 2 | SYN/USD ⭐ | 0.0697 | 85.90 | +2.16% | 4.53x | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 3 | STRK/USD | 0.04041 | 66.38 | -0.76% | 0.93x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | XDC/USD | 0.02462 | 65.75 | +0.00% | 2.63x | STRONG 78/100 | HIGH 60/100 | Watch |
| 5 | SAPIEN/USD | 0.03814 | 62.84 | +0.10% | 0.45x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 6 | HYPE/USD | 61.85 | 57.65 | +0.32% | 0.81x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.27771 | 55.56 | -0.05% | 2.84x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.0707 | 32.60 | -0.03% | 0.53x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00739 | 84.42 | +1.65% | 1.77x | 6282 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | SYN/USD ⭐ | 0.0697 | 69.90 | +2.16% | 4.53x | 839 | STRONG 90/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** MON/USD, SYN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
