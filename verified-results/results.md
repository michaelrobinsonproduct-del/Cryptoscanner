# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:29:01.615794+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49446482303
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 274969b466cdb3996223f889535f867126b6efd8 (atomic ledger/results publication)
**Ledger generation:** 4191 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.1 | 71.668 | 55.432 | +0.30% | +0.25% | 5.54x | 3.3 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FIGHT/USD | 0.0428 | 67.259 | 56.773 | +4.04% | +0.31% | 1.90x | 11.7 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 3 | MON/USD | 0.00755 | 59.849 | 55.261 | +3.85% | +1.08% | 0.92x | 26.6 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1391.26 | 54.972 | 58.860 | +0.56% | -0.13% | 0.68x | 0.1 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | QNT/USD | 112.72 | 42.327 | 47.983 | +1.38% | -0.41% | 0.64x | 8.9 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4775 | 40.874 | 39.828 | +1.60% | +0.36% | 0.92x | 12.9 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XAUT/USD | 3665.2 | 33.466 | 35.923 | +0.50% | -0.03% | 0.77x | 0.8 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.129416 | 31.901 | 37.107 | +0.77% | -0.12% | 0.54x | 12.1 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.09133 | 29.589 | 43.490 | +0.36% | -1.30% | 0.26x | 8.8 | 2026-12-15T02:28:54.729650+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.860 | 1391.26 | -0.13% | 0.68x |
| 2 | FIGHT/USD | 56.773 | 0.0428 | +0.31% | 1.90x |
| 3 | HYPE/USD | 55.432 | 61.1 | +0.25% | 5.54x |
| 4 | MON/USD | 55.261 | 0.00755 | +1.08% | 0.92x |
| 5 | QNT/USD | 47.983 | 112.72 | -0.41% | 0.64x |
| 6 | ALGO/USD | 43.490 | 0.09133 | -1.30% | 0.26x |
| 7 | PEARL/USD | 39.828 | 1.4775 | +0.36% | 0.92x |
| 8 | CAP/USD | 37.107 | 0.129416 | -0.12% | 0.54x |
| 9 | XAUT/USD | 35.923 | 3665.2 | -0.03% | 0.77x |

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

- Persisted scans: 4191; predictions: 40252; observations: 2535328.
- Matured sampled outcomes across 1/6/24/48h: 120185; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49446482303 · **Generation:** 4191 · **Legacy run:** 49446482303
**Main quote time:** 2026-12-15T02:29:01.615794+00:00 · **Legacy report time:** 2026-12-15T02:29:24.499475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.1 | 71.67 | +0.25% | 5.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD ⭐ | 0.0428 | 67.26 | +0.31% | 1.90x | STRONG 84/100 | HIGH 66/100 | Consider small entry |
| 3 | MON/USD | 0.00755 | 59.85 | +1.08% | 0.92x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1391.26 | 54.97 | -0.13% | 0.68x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | QNT/USD | 112.72 | 42.33 | -0.41% | 0.64x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEARL/USD | 1.4775 | 40.87 | +0.36% | 0.92x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 7 | XAUT/USD | 3665.2 | 33.47 | -0.03% | 0.77x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | CAP/USD | 0.129416 | 31.90 | -0.12% | 0.54x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | ALGO/USD | 0.09133 | 29.59 | -1.30% | 0.26x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.04285 | 77.14 | +0.31% | 1.90x | 2674 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 2 | MANTRA/USD | 0.001692 | 70.44 | +2.10% | 1.75x | 1505 | MODERATE 65/100 | EXTREME 89/100 | Do nothing |
| 3 | HYPE/USD ⭐ | 61.18 | 62.59 | +0.25% | 5.54x | 14377 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
