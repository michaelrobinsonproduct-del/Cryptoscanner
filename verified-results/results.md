# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T08:10:04.085075+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47294385522
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 09f56b66713c542b9bcb7561f90a61547b168ca1 (atomic ledger/results publication)
**Ledger generation:** 2972 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09903 | 96.027 | 86.633 | +5.38% | +0.28% | 1.80x | 12.1 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | EVAA/USD | 2.9913 | 93.827 | 71.773 | +5.51% | +7.03% | 0.71x | 16.7 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | STRONG 72/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | TRUMP/USD | 0.8213 | 58.901 | 41.700 | +0.34% | +0.44% | 4.61x | 6.1 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BILL/USD | 0.004436 | 41.154 | 32.873 | +0.80% | +0.68% | 1.49x | 13.5 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRIA/USD | 0.00253 | 21.629 | 22.724 | +0.84% | +1.04% | 0.37x | 27.7 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | CT/USD | 0.1444 | 20.588 | 27.404 | +1.83% | -0.89% | 0.76x | 34.6 | 2026-12-04T08:10:00.088767+00:00 | Not calibrated | WEAK 5/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.633 | 0.09903 | +0.28% | 1.80x |
| 2 | EVAA/USD | 71.773 | 2.9913 | +7.03% | 0.71x |
| 3 | TRUMP/USD | 41.700 | 0.8213 | +0.44% | 4.61x |
| 4 | BILL/USD | 32.873 | 0.004436 | +0.68% | 1.49x |
| 5 | CT/USD | 27.404 | 0.1444 | -0.89% | 0.76x |
| 6 | TRIA/USD | 22.724 | 0.00253 | +1.04% | 0.37x |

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

- Persisted scans: 2972; predictions: 27142; observations: 1802909.
- Matured sampled outcomes across 1/6/24/48h: 74728; gap abstentions: 29629. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 404 (sampled only; not a success-rate estimate).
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

**Writer:** 47294385522 · **Generation:** 2972 · **Legacy run:** 47294385522
**Main quote time:** 2026-12-04T08:10:04.085075+00:00 · **Legacy report time:** 2026-12-04T08:11:08.105412+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09903 | 96.03 | +0.28% | 1.80x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | EVAA/USD | 2.9913 | 93.83 | +7.03% | 0.71x | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 3 | TRUMP/USD ⭐ | 0.8213 | 58.90 | +0.44% | 4.61x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | BILL/USD ⭐ | 0.004436 | 41.15 | +0.68% | 1.49x | STRONG 71/100 | HIGH 66/100 | Watch |
| 5 | TRIA/USD | 0.00253 | 21.63 | +1.04% | 0.37x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 6 | CT/USD | 0.1444 | 20.59 | -0.89% | 0.76x | WEAK 5/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09895 | 99.44 | +2.15% | 4.12x | 53553 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8236 | 46.23 | +0.44% | 4.61x | 8134 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD | 0.090242 | 41.59 | +0.35% | 1.02x | 7553 | MODERATE 56/100 | HIGH 67/100 | Watch |
| 4 | BILL/USD ⭐ | 0.00443 | 36.34 | +0.68% | 1.49x | 4496 | MODERATE 68/100 | HIGH 66/100 | Watch |
| 5 | SPACE/USD | 0.006144 | 32.47 | +0.58% | 1.53x | 4464 | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD, TRUMP/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
