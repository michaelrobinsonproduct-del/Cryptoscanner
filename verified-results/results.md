# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T01:14:07.051839+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52422090723
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cabab159d3e1d0d00153570feb191dc3a5a9885 (atomic ledger/results publication)
**Ledger generation:** 5734 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10821 | 68.888 | 50.542 | +1.50% | +0.67% | 35.93x | 4.6 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.967 | 63.070 | 55.053 | +0.68% | -0.20% | 1.90x | 9.5 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1577.43 | 59.549 | 55.790 | +0.28% | +0.02% | 1.36x | 2.3 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.08905 | 54.452 | 46.681 | +0.62% | +0.99% | 1.28x | 1.1 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.27 | 50.227 | 57.213 | +0.52% | -0.19% | 0.40x | 2.9 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | OPEN/USD | 0.07513 | 47.237 | 28.810 | +0.59% | +0.69% | 5.22x | 12.0 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003505 | 46.253 | 47.285 | +0.31% | -0.54% | 1.17x | 8.6 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | STRK/USD | 0.05545 | 43.021 | 47.260 | +1.74% | +0.80% | 0.17x | 10.8 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | RIVER/USD | 1.431 | 41.135 | 38.452 | +1.61% | +0.62% | 0.96x | 10.5 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.72307 | 33.433 | 34.502 | +0.69% | -0.33% | 1.06x | 28.1 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | JTO/USD | 0.16945 | 32.205 | 28.303 | +0.39% | +0.11% | 1.34x | 10.6 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.7756 | 23.311 | 30.057 | +1.11% | -0.08% | 0.36x | 20.7 | 2026-12-29T01:13:58.472531+00:00 | Not calibrated | WEAK 7/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 57.213 | 69.27 | -0.19% | 0.40x |
| 2 | ETH/USD | 55.790 | 1577.43 | +0.02% | 1.36x |
| 3 | VVV/USD | 55.053 | 36.967 | -0.20% | 1.90x |
| 4 | ALGO/USD | 50.542 | 0.10821 | +0.67% | 35.93x |
| 5 | PUMP/USD | 47.285 | 0.003505 | -0.54% | 1.17x |
| 6 | STRK/USD | 47.260 | 0.05545 | +0.80% | 0.17x |
| 7 | CC/USD | 46.681 | 0.08905 | +0.99% | 1.28x |
| 8 | RIVER/USD | 38.452 | 1.431 | +0.62% | 0.96x |
| 9 | DGAI/USD | 34.502 | 0.72307 | -0.33% | 1.06x |
| 10 | TRUMP/USD | 30.057 | 0.7756 | -0.08% | 0.36x |
| 11 | OPEN/USD | 28.810 | 0.07513 | +0.69% | 5.22x |
| 12 | JTO/USD | 28.303 | 0.16945 | +0.11% | 1.34x |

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

- Persisted scans: 5734; predictions: 54935; observations: 3462692.
- Matured sampled outcomes across 1/6/24/48h: 167688; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52422090723 · **Generation:** 5734 · **Legacy run:** 52422090723
**Main quote time:** 2026-12-29T01:14:07.051839+00:00 · **Legacy report time:** 2026-12-29T01:14:44.944964+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10821 | 68.89 | +0.67% | 35.93x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 36.967 | 63.07 | -0.20% | 1.90x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1577.43 | 59.55 | +0.02% | 1.36x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.08905 | 54.45 | +0.99% | 1.28x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 69.27 | 50.23 | -0.19% | 0.40x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | OPEN/USD ⭐ | 0.07513 | 47.24 | +0.69% | 5.22x | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 7 | PUMP/USD | 0.003505 | 46.25 | -0.54% | 1.17x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | STRK/USD | 0.05545 | 43.02 | +0.80% | 0.17x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | RIVER/USD | 1.431 | 41.14 | +0.62% | 0.96x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 10 | DGAI/USD | 0.72307 | 33.43 | -0.33% | 1.06x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | JTO/USD | 0.16945 | 32.20 | +0.11% | 1.34x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 12 | TRUMP/USD | 0.7756 | 23.31 | -0.08% | 0.36x | WEAK 7/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10821 | 61.33 | +0.67% | 35.93x | 6108 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08905 | 54.04 | +0.99% | 1.28x | 10778 | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | OPEN/USD ⭐ | 0.07513 | 43.87 | +0.69% | 5.22x | 5781 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, CC/USD, OPEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
