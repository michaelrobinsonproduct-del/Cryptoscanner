# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:10:27.306990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49452027359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 24a37bd5436377ee8701df8fb8b1c988bb46eff4 (atomic ledger/results publication)
**Ledger generation:** 4196 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00783 | 104.277 | 81.205 | +7.70% | +1.95% | 2.33x | 12.8 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 112.86 | 40.928 | 50.154 | +1.50% | -0.85% | 0.50x | 6.2 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09161 | 39.987 | 44.113 | +0.67% | +0.35% | 0.41x | 8.7 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRX/USD | 0.279246 | 32.015 | 40.920 | +0.36% | -0.02% | 0.12x | 1.2 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TIA/USD | 0.2268 | 31.833 | 33.799 | +0.53% | +0.98% | 0.31x | 4.4 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XAUT/USD | 3674.3 | 28.656 | 37.818 | +0.75% | +0.06% | 0.05x | 0.8 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.129161 | 27.489 | 33.553 | +0.57% | +0.22% | 0.28x | 16.4 | 2026-12-15T03:10:20.608459+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 81.205 | 0.00783 | +1.95% | 2.33x |
| 2 | QNT/USD | 50.154 | 112.86 | -0.85% | 0.50x |
| 3 | ALGO/USD | 44.113 | 0.09161 | +0.35% | 0.41x |
| 4 | TRX/USD | 40.920 | 0.279246 | -0.02% | 0.12x |
| 5 | XAUT/USD | 37.818 | 3674.3 | +0.06% | 0.05x |
| 6 | TIA/USD | 33.799 | 0.2268 | +0.98% | 0.31x |
| 7 | CAP/USD | 33.553 | 0.129161 | +0.22% | 0.28x |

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

- Persisted scans: 4196; predictions: 40301; observations: 2538338.
- Matured sampled outcomes across 1/6/24/48h: 120304; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49452027359 · **Generation:** 4196 · **Legacy run:** 49452027359
**Main quote time:** 2026-12-15T03:10:27.306990+00:00 · **Legacy report time:** 2026-12-15T03:10:57.646159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00783 | 104.28 | +1.95% | 2.33x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | QNT/USD | 112.86 | 40.93 | -0.85% | 0.50x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ALGO/USD | 0.09161 | 39.99 | +0.35% | 0.41x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRX/USD | 0.279246 | 32.02 | -0.02% | 0.12x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TIA/USD | 0.2268 | 31.83 | +0.98% | 0.31x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 6 | XAUT/USD | 3674.3 | 28.66 | +0.06% | 0.05x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 7 | CAP/USD | 0.129161 | 27.49 | +0.22% | 0.28x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00784 | 88.75 | +1.95% | 2.33x | 7303 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
