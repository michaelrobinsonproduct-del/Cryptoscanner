# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:43:58.185411+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49448111651
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 051c13e4b025f2becec241f42e8538a682ee7bd0 (atomic ledger/results publication)
**Ledger generation:** 4193 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00762 | 83.692 | 68.873 | +4.81% | +1.74% | 1.61x | 13.1 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.74869 | 62.608 | 58.042 | +0.44% | +0.23% | 1.34x | 0.1 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRX/USD | 0.27922 | 57.611 | 41.118 | +0.35% | +0.30% | 4.98x | 1.0 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 113.14 | 45.540 | 51.113 | +1.75% | +0.78% | 0.05x | 8.0 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CAP/USD | 0.129211 | 45.153 | 39.745 | +0.61% | -0.24% | 1.66x | 4.6 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09139 | 38.974 | 44.380 | +0.43% | +0.14% | 0.39x | 7.7 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4678 | 35.957 | 33.732 | +0.93% | +0.36% | 1.04x | 15.7 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | FIGHT/USD | 0.04208 | 34.436 | 39.646 | +2.28% | +0.26% | 0.35x | 21.4 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3665.6 | 33.034 | 36.405 | +0.51% | +0.40% | 0.46x | 0.3 | 2026-12-15T02:43:50.870128+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.873 | 0.00762 | +1.74% | 1.61x |
| 2 | XRP/USD | 58.042 | 0.74869 | +0.23% | 1.34x |
| 3 | QNT/USD | 51.113 | 113.14 | +0.78% | 0.05x |
| 4 | ALGO/USD | 44.380 | 0.09139 | +0.14% | 0.39x |
| 5 | TRX/USD | 41.118 | 0.27922 | +0.30% | 4.98x |
| 6 | CAP/USD | 39.745 | 0.129211 | -0.24% | 1.66x |
| 7 | FIGHT/USD | 39.646 | 0.04208 | +0.26% | 0.35x |
| 8 | XAUT/USD | 36.405 | 3665.6 | +0.40% | 0.46x |
| 9 | PEARL/USD | 33.732 | 1.4678 | +0.36% | 1.04x |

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

- Persisted scans: 4193; predictions: 40272; observations: 2536532.
- Matured sampled outcomes across 1/6/24/48h: 120239; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49448111651 · **Generation:** 4193 · **Legacy run:** 49448111651
**Main quote time:** 2026-12-15T02:43:58.185411+00:00 · **Legacy report time:** 2026-12-15T02:44:29.005806+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00762 | 83.69 | +1.74% | 1.61x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.74869 | 62.61 | +0.23% | 1.34x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.27922 | 57.61 | +0.30% | 4.98x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | QNT/USD | 113.14 | 45.54 | +0.78% | 0.05x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 5 | CAP/USD | 0.129211 | 45.15 | -0.24% | 1.66x | WEAK 43/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.09139 | 38.97 | +0.14% | 0.39x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4678 | 35.96 | +0.36% | 1.04x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 8 | FIGHT/USD | 0.04208 | 34.44 | +0.26% | 0.35x | WEAK 37/100 | EXTREME 87/100 | Do nothing |
| 9 | XAUT/USD | 3665.6 | 33.03 | +0.40% | 0.46x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00763 | 84.72 | +1.74% | 1.61x | 7044 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.74862 | 58.20 | +0.23% | 1.34x | 23749 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 61.04 | 57.24 | +0.48% | 6.11x | 14501 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | TRX/USD ⭐ | 0.279277 | 52.34 | +0.30% | 4.98x | 4387 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | PEARL/USD ⭐ | 1.4681 | 40.40 | +0.36% | 1.04x | 6224 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, XRP/USD, TRX/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
