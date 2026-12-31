# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T08:21:16.264617+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52929596411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d209ab2425425693f06361b761cfc694a0cdcc25 (atomic ledger/results publication)
**Ledger generation:** 6032 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10744 | 106.959 | 97.207 | +10.39% | +0.32% | 1.82x | 5.6 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.6 | 103.628 | 89.848 | +5.18% | -0.24% | 9.25x | 2.9 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0806 | 95.022 | 94.423 | +9.53% | -0.54% | 1.33x | 11.2 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ETH/USD | 1637.69 | 86.321 | 73.903 | +2.70% | -0.37% | 2.43x | 0.1 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ATOM/USD | 0.9948 | 85.856 | 71.610 | +8.63% | -0.15% | 9.66x | 10.0 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | DASH/USD | 36.283 | 84.523 | 94.151 | +6.04% | -0.71% | 0.39x | 6.3 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 1042.92 | 83.003 | 95.449 | +7.14% | -1.48% | 0.49x | 9.1 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0480204 | 82.145 | 67.949 | +2.10% | -0.16% | 2.65x | 0.9 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.567 | 79.622 | 68.739 | +2.09% | -0.82% | 2.78x | 1.8 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 51078 | 71.478 | 70.423 | +2.26% | -0.20% | 1.20x | 0.8 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LTC/USD | 41.51 | 68.766 | 76.121 | +3.36% | -0.29% | 0.41x | 4.8 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | VVV/USD | 36.62 | 64.143 | 52.817 | +0.31% | -0.42% | 2.34x | 8.7 | 2026-12-31T08:21:08.101324+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.207 | 0.10744 | +0.32% | 1.82x |
| 2 | ZEC/USD | 95.449 | 1042.92 | -1.48% | 0.49x |
| 3 | STRK/USD | 94.423 | 0.0806 | -0.54% | 1.33x |
| 4 | DASH/USD | 94.151 | 36.283 | -0.71% | 0.39x |
| 5 | HYPE/USD | 89.848 | 69.6 | -0.24% | 9.25x |
| 6 | LTC/USD | 76.121 | 41.51 | -0.29% | 0.41x |
| 7 | ETH/USD | 73.903 | 1637.69 | -0.37% | 2.43x |
| 8 | ATOM/USD | 71.610 | 0.9948 | -0.15% | 9.66x |
| 9 | XBT/USD | 70.423 | 51078 | -0.20% | 1.20x |
| 10 | SUI/USD | 68.739 | 0.567 | -0.82% | 2.78x |
| 11 | XDG/USD | 67.949 | 0.0480204 | -0.16% | 2.65x |
| 12 | VVV/USD | 52.817 | 36.62 | -0.42% | 2.34x |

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

- Persisted scans: 6032; predictions: 58404; observations: 3642903.
- Matured sampled outcomes across 1/6/24/48h: 179310; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1225 (sampled only; not a success-rate estimate).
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

**Writer:** 52929596411 · **Generation:** 6032 · **Legacy run:** 52929596411
**Main quote time:** 2026-12-31T08:21:16.264617+00:00 · **Legacy report time:** 2026-12-31T08:21:58.542552+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10744 | 106.96 | +0.32% | 1.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 69.6 | 103.63 | -0.24% | 9.25x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.0806 | 95.02 | -0.54% | 1.33x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 4 | ETH/USD | 1637.69 | 86.32 | -0.37% | 2.43x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | ATOM/USD | 0.9948 | 85.86 | -0.15% | 9.66x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 6 | DASH/USD | 36.283 | 84.52 | -0.71% | 0.39x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 1042.92 | 83.00 | -1.48% | 0.49x | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XDG/USD | 0.0480204 | 82.15 | -0.16% | 2.65x | STRONG 71/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.567 | 79.62 | -0.82% | 2.78x | STRONG 70/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 51078 | 71.48 | -0.20% | 1.20x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 11 | LTC/USD | 41.51 | 68.77 | -0.29% | 0.41x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | VVV/USD | 36.62 | 64.14 | -0.42% | 2.34x | MODERATE 62/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10754 | 96.79 | +0.32% | 1.82x | 17127 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
