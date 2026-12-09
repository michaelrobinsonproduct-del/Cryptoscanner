# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T22:59:53.740564+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48425137946
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6664e49b499b18a052933c19f985dd45a1adf3a3 (atomic ledger/results publication)
**Ledger generation:** 3600 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.07 | 116.106 | 98.439 | +8.01% | +0.53% | 6.74x | 3.1 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50348.3 | 106.397 | 99.990 | +6.46% | +0.31% | 1.48x | 0.0 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.51429 | 96.263 | 78.323 | +3.42% | +0.59% | 5.42x | 1.2 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1509.36 | 94.703 | 94.652 | +5.67% | +0.21% | 0.90x | 0.1 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 24.313 | 92.854 | 82.845 | +5.72% | +0.46% | 1.77x | 7.0 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 62.18 | 87.429 | 83.519 | +4.19% | +0.13% | 1.33x | 1.6 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092978 | 86.346 | 82.303 | +11.51% | +0.80% | 1.01x | 3.3 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AAVE/USD | 92.45 | 82.431 | 79.069 | +4.45% | +0.70% | 0.99x | 4.3 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0493388 | 72.606 | 66.362 | +1.68% | +0.21% | 1.52x | 0.8 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ZEC/USD | 773.51 | 72.015 | 55.859 | +0.49% | +0.23% | 3.65x | 5.2 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.81537 | 72.011 | 78.784 | +3.41% | -0.01% | 0.33x | 0.1 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.07432 | 71.592 | 75.839 | +5.64% | -0.13% | 0.64x | 13.4 | 2026-12-09T22:59:47.411060+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50348.3 | +0.31% | 1.48x |
| 2 | HYPE/USD | 98.439 | 64.07 | +0.53% | 6.74x |
| 3 | ETH/USD | 94.652 | 1509.36 | +0.21% | 0.90x |
| 4 | SOL/USD | 83.519 | 62.18 | +0.13% | 1.33x |
| 5 | VVV/USD | 82.845 | 24.313 | +0.46% | 1.77x |
| 6 | CAP/USD | 82.303 | 0.092978 | +0.80% | 1.01x |
| 7 | AAVE/USD | 79.069 | 92.45 | +0.70% | 0.99x |
| 8 | XRP/USD | 78.784 | 0.81537 | -0.01% | 0.33x |
| 9 | LINK/USD | 78.323 | 7.51429 | +0.59% | 5.42x |
| 10 | TRUST/USD | 75.839 | 0.07432 | -0.13% | 0.64x |
| 11 | XDG/USD | 66.362 | 0.0493388 | +0.21% | 1.52x |
| 12 | ZEC/USD | 55.859 | 773.51 | +0.23% | 3.65x |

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

- Persisted scans: 3600; predictions: 33928; observations: 2181366.
- Matured sampled outcomes across 1/6/24/48h: 95222; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48425137946 · **Generation:** 3600 · **Legacy run:** 48425137946
**Main quote time:** 2026-12-09T22:59:53.740564+00:00 · **Legacy report time:** 2026-12-09T23:00:31.726963+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.07 | 116.11 | +0.53% | 6.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50348.3 | 106.40 | +0.31% | 1.48x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 7.51429 | 96.26 | +0.59% | 5.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1509.36 | 94.70 | +0.21% | 0.90x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD ⭐ | 24.313 | 92.85 | +0.46% | 1.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 62.18 | 87.43 | +0.13% | 1.33x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | CAP/USD ⭐ | 0.092978 | 86.35 | +0.80% | 1.01x | STRONG 88/100 | HIGH 62/100 | Watch |
| 8 | AAVE/USD | 92.45 | 82.43 | +0.70% | 0.99x | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0493388 | 72.61 | +0.21% | 1.52x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 10 | ZEC/USD | 773.51 | 72.02 | +0.23% | 3.65x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD | 0.81537 | 72.01 | -0.01% | 0.33x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | TRUST/USD | 0.07432 | 71.59 | -0.13% | 0.64x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 50358.8 | 100.00 | +0.19% | 1.67x | 177031 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.51633 | 91.00 | +0.31% | 12.51x | 8931 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 24.313 | 83.81 | +0.15% | 1.89x | 8365 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD ⭐ | 0.092905 | 77.59 | +0.48% | 1.19x | 13780 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XBT/USD, LINK/USD, VVV/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
