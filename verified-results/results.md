# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T15:34:46.887226+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51369240759
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3460ffa6bd778dc8971a2d68012d1eebf6a8a3cc (atomic ledger/results publication)
**Ledger generation:** 5169 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.2128 | 86.940 | 66.923 | +8.77% | +1.05% | 2.48x | 20.7 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | MON/USD | 0.00857 | 81.275 | 80.720 | +7.26% | -0.12% | 1.11x | 11.7 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | JTO/USD | 0.15455 | 63.038 | 61.615 | +4.89% | -0.32% | 1.30x | 9.1 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 29.849 | 63.014 | 55.546 | +0.97% | +0.23% | 1.63x | 7.0 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDC/USD | 0.02517 | 25.845 | 30.239 | +1.29% | -0.63% | 0.88x | 19.9 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | XTEN/USD | 0.1675 | 20.206 | 15.262 | +0.30% | -1.00% | 2.00x | 35.9 | 2026-12-23T15:34:43.863783+00:00 | Not calibrated | WEAK 15/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.720 | 0.00857 | -0.12% | 1.11x |
| 2 | RIVER/USD | 66.923 | 1.2128 | +1.05% | 2.48x |
| 3 | JTO/USD | 61.615 | 0.15455 | -0.32% | 1.30x |
| 4 | VVV/USD | 55.546 | 29.849 | +0.23% | 1.63x |
| 5 | XDC/USD | 30.239 | 0.02517 | -0.63% | 0.88x |
| 6 | XTEN/USD | 15.262 | 0.1675 | -1.00% | 2.00x |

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

- Persisted scans: 5169; predictions: 49953; observations: 3121821.
- Matured sampled outcomes across 1/6/24/48h: 147163; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1063 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51369240759 · **Generation:** 5169 · **Legacy run:** 51369240759
**Main quote time:** 2026-12-23T15:34:46.887226+00:00 · **Legacy report time:** 2026-12-23T15:35:34.608347+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2128 | 86.94 | +1.05% | 2.48x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD ⭐ | 0.00857 | 81.28 | -0.12% | 1.11x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 3 | JTO/USD | 0.15455 | 63.04 | -0.32% | 1.30x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 4 | VVV/USD | 29.849 | 63.01 | +0.23% | 1.63x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | XDC/USD | 0.02517 | 25.84 | -0.63% | 0.88x | WEAK 13/100 | EXTREME 86/100 | Do nothing |
| 6 | XTEN/USD | 0.1675 | 20.21 | -1.00% | 2.00x | WEAK 15/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00857 | 80.81 | +0.47% | 1.62x | 7589 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.2128 | 76.98 | +0.77% | 1.83x | 2828 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** RIVER/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
