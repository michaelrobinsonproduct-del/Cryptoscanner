# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T02:32:05.304002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52209244583
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30c2b4873941d6b8ef0ab942a872e19663a22857 (atomic ledger/results publication)
**Ledger generation:** 5628 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3699 | 53.716 | 47.266 | +2.92% | +0.60% | 1.34x | 11.7 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2057 | 47.073 | 44.916 | +0.47% | +0.78% | 0.83x | 4.1 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CC/USD | 0.08953 | 46.678 | 40.458 | +0.97% | +0.04% | 1.60x | 3.4 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03937 | 44.176 | 47.165 | +0.48% | -0.08% | 0.74x | 2.5 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.0444 | 41.411 | 35.935 | +0.79% | +0.14% | 1.48x | 2.3 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ICP/USD | 1.407 | 24.069 | 28.181 | +0.36% | +0.28% | 0.45x | 14.2 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | AKT/USD | 0.3459 | 18.970 | 28.561 | +0.38% | -0.06% | 0.07x | 14.5 | 2026-12-28T02:31:59.289986+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 47.266 | 1.3699 | +0.60% | 1.34x |
| 2 | NIGHT/USD | 47.165 | 0.03937 | -0.08% | 0.74x |
| 3 | NEAR/USD | 44.916 | 2.2057 | +0.78% | 0.83x |
| 4 | CC/USD | 40.458 | 0.08953 | +0.04% | 1.60x |
| 5 | SKY/USD | 35.935 | 0.0444 | +0.14% | 1.48x |
| 6 | AKT/USD | 28.561 | 0.3459 | -0.06% | 0.07x |
| 7 | ICP/USD | 28.181 | 1.407 | +0.28% | 0.45x |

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

- Persisted scans: 5628; predictions: 54299; observations: 3398607.
- Matured sampled outcomes across 1/6/24/48h: 165091; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52209244583 · **Generation:** 5628 · **Legacy run:** 52209244583
**Main quote time:** 2026-12-28T02:32:05.304002+00:00 · **Legacy report time:** 2026-12-28T02:32:37.506245+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3699 | 53.72 | +0.60% | 1.34x | STRONG 77/100 | HIGH 66/100 | Watch |
| 2 | NEAR/USD | 2.2057 | 47.07 | +0.78% | 0.83x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 3 | CC/USD | 0.08953 | 46.68 | +0.04% | 1.60x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 4 | NIGHT/USD | 0.03937 | 44.18 | -0.08% | 0.74x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SKY/USD ⭐ | 0.0444 | 41.41 | +0.14% | 1.48x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 6 | ICP/USD | 1.407 | 24.07 | +0.28% | 0.45x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 7 | AKT/USD | 0.3459 | 18.97 | -0.06% | 0.07x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3699 | 61.84 | +0.60% | 1.34x | 2904 | STRONG 81/100 | HIGH 66/100 | Watch |
| 2 | SKY/USD ⭐ | 0.0444 | 40.38 | +0.14% | 1.48x | 2054 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** RIVER/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
