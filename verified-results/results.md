# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T22:00:12.606709+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48883878821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1c680c3c1c399443329db1593ebe2c03a9665ed (atomic ledger/results publication)
**Ledger generation:** 3836 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.98 | 102.457 | 97.431 | +8.19% | +0.39% | 1.31x | 5.1 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SENT/USD | 0.025815 | 74.940 | 68.506 | +11.22% | +0.53% | 1.38x | 15.1 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | PAXG/USD | 3707.19 | 66.568 | 51.149 | +1.61% | +0.08% | 7.29x | 3.0 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121691 | 63.981 | 73.203 | +3.75% | -0.17% | 0.16x | 12.5 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.09989 | 63.865 | 71.138 | +3.45% | +0.05% | 0.25x | 16.0 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XAUT/USD | 3709 | 58.154 | 42.641 | +1.42% | +0.10% | 6.85x | 0.3 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5771 | 56.106 | 61.627 | +1.21% | -0.03% | 0.47x | 3.5 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BCH/USD | 188.3 | 51.688 | 58.650 | +3.62% | -0.25% | 0.43x | 7.4 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0471327 | 40.433 | 49.178 | +0.51% | +0.07% | 0.09x | 8.1 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 443.45 | 36.612 | 38.574 | +0.70% | +0.02% | 0.80x | 5.9 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 11 | UNI/USD | 3.749 | 30.627 | 35.867 | +0.53% | +0.08% | 0.44x | 7.2 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5392 | 30.551 | 39.058 | +1.14% | -0.13% | 0.21x | 7.4 | 2026-12-11T22:00:05.851889+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.431 | 38.98 | +0.39% | 1.31x |
| 2 | XLM/USD | 73.203 | 0.121691 | -0.17% | 0.16x |
| 3 | ALGO/USD | 71.138 | 0.09989 | +0.05% | 0.25x |
| 4 | SENT/USD | 68.506 | 0.025815 | +0.53% | 1.38x |
| 5 | SUI/USD | 61.627 | 0.5771 | -0.03% | 0.47x |
| 6 | BCH/USD | 58.650 | 188.3 | -0.25% | 0.43x |
| 7 | PAXG/USD | 51.149 | 3707.19 | +0.08% | 7.29x |
| 8 | XDG/USD | 49.178 | 0.0471327 | +0.07% | 0.09x |
| 9 | XAUT/USD | 42.641 | 3709 | +0.10% | 6.85x |
| 10 | DOT/USD | 39.058 | 0.5392 | -0.13% | 0.21x |
| 11 | BNB/USD | 38.574 | 443.45 | +0.02% | 0.80x |
| 12 | UNI/USD | 35.867 | 3.749 | +0.08% | 0.44x |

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

- Persisted scans: 3836; predictions: 36283; observations: 2321726.
- Matured sampled outcomes across 1/6/24/48h: 104339; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 746 (sampled only; not a success-rate estimate).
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

**Writer:** 48883878821 · **Generation:** 3836 · **Legacy run:** 48883878821
**Main quote time:** 2026-12-11T22:00:12.606709+00:00 · **Legacy report time:** 2026-12-11T22:00:47.448637+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.98 | 102.46 | +0.39% | 1.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025815 | 74.94 | +0.53% | 1.38x | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 3 | PAXG/USD | 3707.19 | 66.57 | +0.08% | 7.29x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.121691 | 63.98 | -0.17% | 0.16x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | ALGO/USD | 0.09989 | 63.87 | +0.05% | 0.25x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 6 | XAUT/USD | 3709 | 58.15 | +0.10% | 6.85x | STRONG 74/100 | HIGH 60/100 | Watch |
| 7 | SUI/USD | 0.5771 | 56.11 | -0.03% | 0.47x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BCH/USD | 188.3 | 51.69 | -0.25% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0471327 | 40.43 | +0.07% | 0.09x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 443.45 | 36.61 | +0.02% | 0.80x | WEAK 38/100 | HIGH 67/100 | Watch |
| 11 | UNI/USD | 3.749 | 30.63 | +0.08% | 0.44x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 12 | DOT/USD | 0.5392 | 30.55 | -0.13% | 0.21x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.86 | 92.09 | +0.39% | 1.31x | 21105 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | AKE/USD | 0.00060035 | 75.74 | +1.20% | 1.08x | 7789 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 3 | SENT/USD ⭐ | 0.025815 | 73.74 | +0.53% | 1.38x | 5656 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** LTC/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
