# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T03:29:02.762982+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48464127706
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6aa2a50ab4f31f925d10c7e22418669a45dbcde4 (atomic ledger/results publication)
**Ledger generation:** 3625 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08093 | 97.343 | 67.777 | +5.24% | +2.91% | 3.56x | 23.5 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.574 | 91.174 | 65.453 | +2.89% | +2.14% | 15.57x | 9.8 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 808.37 | 88.035 | 64.122 | +1.72% | +2.67% | 2.06x | 5.8 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 361.55 | 73.956 | 57.069 | +1.21% | +1.04% | 2.17x | 12.8 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | DOT/USD | 0.5441 | 66.191 | 46.369 | +1.04% | +0.96% | 6.78x | 11.0 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 151.5356 | 58.283 | 59.216 | +0.94% | +0.52% | 0.65x | 4.7 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FET/USD | 0.088 | 55.385 | 50.202 | +1.27% | +0.34% | 1.35x | 11.4 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09454 | 52.511 | 56.188 | +0.50% | +0.75% | 0.26x | 2.1 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4558 | 45.566 | 39.490 | +1.20% | +0.17% | 1.53x | 2.8 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 10 | JUP/USD | 0.20674 | 29.753 | 32.826 | +1.30% | +0.34% | 0.52x | 16.0 | 2026-12-10T03:28:56.480686+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.777 | 0.08093 | +2.91% | 3.56x |
| 2 | VVV/USD | 65.453 | 25.574 | +2.14% | 15.57x |
| 3 | ZEC/USD | 64.122 | 808.37 | +2.67% | 2.06x |
| 4 | TAO/USD | 59.216 | 151.5356 | +0.52% | 0.65x |
| 5 | XMR/USD | 57.069 | 361.55 | +1.04% | 2.17x |
| 6 | ALGO/USD | 56.188 | 0.09454 | +0.75% | 0.26x |
| 7 | FET/USD | 50.202 | 0.088 | +0.34% | 1.35x |
| 8 | DOT/USD | 46.369 | 0.5441 | +0.96% | 6.78x |
| 9 | PEARL/USD | 39.490 | 1.4558 | +0.17% | 1.53x |
| 10 | JUP/USD | 32.826 | 0.20674 | +0.34% | 0.52x |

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

- Persisted scans: 3625; predictions: 34075; observations: 2196316.
- Matured sampled outcomes across 1/6/24/48h: 96000; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 635 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48464127706 · **Generation:** 3625 · **Legacy run:** 48464127706
**Main quote time:** 2026-12-10T03:29:02.762982+00:00 · **Legacy report time:** 2026-12-10T03:29:33.132852+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08093 | 97.34 | +2.91% | 3.56x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.574 | 91.17 | +2.14% | 15.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 808.37 | 88.04 | +2.67% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 361.55 | 73.96 | +1.04% | 2.17x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 5 | DOT/USD ⭐ | 0.5441 | 66.19 | +0.96% | 6.78x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 6 | TAO/USD | 151.5356 | 58.28 | +0.52% | 0.65x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | FET/USD ⭐ | 0.088 | 55.38 | +0.34% | 1.35x | STRONG 78/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD | 0.09454 | 52.51 | +0.75% | 0.26x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD ⭐ | 1.4558 | 45.57 | +0.17% | 1.53x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 10 | JUP/USD | 0.20674 | 29.75 | +0.34% | 0.52x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08144 | 93.76 | +2.91% | 3.56x | 12550 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.599 | 84.43 | +2.14% | 15.57x | 10300 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 808.06 | 72.26 | +2.67% | 2.06x | 28219 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.5433 | 63.66 | +0.96% | 6.78x | 10278 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD ⭐ | 361.55 | 59.31 | +1.04% | 2.17x | 8303 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | FET/USD ⭐ | 0.0881 | 51.21 | +0.34% | 1.35x | 8415 | STRONG 71/100 | HIGH 67/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4552 | 50.82 | +0.17% | 1.53x | 3656 | STRONG 70/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TRUST/USD, VVV/USD, ZEC/USD, XMR/USD, DOT/USD, FET/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
