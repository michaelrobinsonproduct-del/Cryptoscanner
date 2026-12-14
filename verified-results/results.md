# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:32:20.167976+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49309486920
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 79b998c642b98f0dc651a75053d3e2f53f700a13 (atomic ledger/results publication)
**Ledger generation:** 4120 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0074 | 98.829 | 77.656 | +9.47% | +1.23% | 3.29x | 13.5 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 157.3576 | 81.838 | 92.769 | +6.13% | -0.67% | 0.24x | 9.7 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.805 | 73.548 | 66.607 | +9.87% | +0.51% | 1.44x | 24.9 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | SOL/USD | 57.63 | 54.869 | 56.570 | +0.35% | -0.38% | 1.02x | 1.7 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRX/USD | 0.27809 | 54.103 | 39.365 | +0.68% | -0.05% | 2.58x | 2.3 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.33 | 53.684 | 62.617 | +1.43% | -0.43% | 0.32x | 4.8 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | WLD/USD | 0.2081 | 48.161 | 35.797 | +0.73% | -0.53% | 8.18x | 4.8 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.35011 | 40.353 | 48.229 | +3.02% | -0.68% | 0.55x | 7.9 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07184 | 39.617 | 47.066 | +2.44% | -0.50% | 0.50x | 7.0 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.0935 | 35.717 | 38.948 | +0.59% | +0.30% | 0.53x | 9.6 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.05813 | 29.232 | 28.379 | +0.59% | -0.84% | 1.50x | 15.5 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.562 | 28.534 | 37.228 | +1.02% | -0.18% | 0.22x | 5.3 | 2026-12-14T14:32:13.493850+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 92.769 | 157.3576 | -0.67% | 0.24x |
| 2 | MON/USD | 77.656 | 0.0074 | +1.23% | 3.29x |
| 3 | TRUMP/USD | 66.607 | 0.805 | +0.51% | 1.44x |
| 4 | HYPE/USD | 62.617 | 62.33 | -0.43% | 0.32x |
| 5 | SOL/USD | 56.570 | 57.63 | -0.38% | 1.02x |
| 6 | MORPHO/USD | 48.229 | 1.35011 | -0.68% | 0.55x |
| 7 | CC/USD | 47.066 | 0.07184 | -0.50% | 0.50x |
| 8 | TRX/USD | 39.365 | 0.27809 | -0.05% | 2.58x |
| 9 | ALGO/USD | 38.948 | 0.0935 | +0.30% | 0.53x |
| 10 | DOT/USD | 37.228 | 0.562 | -0.18% | 0.22x |
| 11 | WLD/USD | 35.797 | 0.2081 | -0.53% | 8.18x |
| 12 | FARTCOIN/USD | 28.379 | 0.05813 | -0.84% | 1.50x |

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

- Persisted scans: 4120; predictions: 39612; observations: 2492596.
- Matured sampled outcomes across 1/6/24/48h: 117547; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49309486920 · **Generation:** 4120 · **Legacy run:** 49309486920
**Main quote time:** 2026-12-14T14:32:20.167976+00:00 · **Legacy report time:** 2026-12-14T14:33:11.065570+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0074 | 98.83 | +1.23% | 3.29x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TAO/USD | 157.3576 | 81.84 | -0.67% | 0.24x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.805 | 73.55 | +0.51% | 1.44x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 4 | SOL/USD | 57.63 | 54.87 | -0.38% | 1.02x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | TRX/USD | 0.27809 | 54.10 | -0.05% | 2.58x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 6 | HYPE/USD | 62.33 | 53.68 | -0.43% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | WLD/USD | 0.2081 | 48.16 | -0.53% | 8.18x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 8 | MORPHO/USD | 1.35011 | 40.35 | -0.68% | 0.55x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 9 | CC/USD | 0.07184 | 39.62 | -0.50% | 0.50x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | ALGO/USD | 0.0935 | 35.72 | +0.30% | 0.53x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | FARTCOIN/USD | 0.05813 | 29.23 | -0.84% | 1.50x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | DOT/USD | 0.562 | 28.53 | -0.18% | 0.22x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00738 | 87.34 | +1.23% | 3.29x | 5388 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8066 | 75.72 | +0.51% | 1.44x | 2961 | STRONG 88/100 | HIGH 66/100 | Watch |

**Same-run overlap:** MON/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
