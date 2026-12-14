# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T01:41:20.676443+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49192603597
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a7a0e4ce4560d615c0bc7c36b869603e35d0436 (atomic ledger/results publication)
**Ledger generation:** 4059 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9866 | 61.732 | 47.458 | +0.78% | -0.15% | 5.20x | 4.5 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5173 | 59.057 | 55.149 | +0.45% | -0.10% | 1.44x | 6.0 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02689 | 58.251 | 43.064 | +2.28% | +0.04% | 2.67x | 11.2 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ADA/USD | 0.12476 | 57.664 | 41.701 | +0.87% | +0.19% | 4.64x | 4.6 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.0476 | 50.671 | 36.146 | +0.83% | +0.04% | 2.43x | 4.2 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.652e-06 | 48.521 | 39.923 | +0.91% | -0.11% | 1.91x | 5.5 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 7 | MON/USD | 0.00689 | 39.490 | 40.444 | +1.92% | +0.15% | 0.83x | 14.5 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5593 | 38.656 | 34.787 | +0.54% | +0.27% | 1.25x | 1.8 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | MODERATE 54/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09319 | 31.070 | 37.946 | +0.26% | -0.34% | 0.48x | 9.7 | 2026-12-14T01:41:13.708150+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 55.149 | 2.5173 | -0.10% | 1.44x |
| 2 | UNI/USD | 47.458 | 3.9866 | -0.15% | 5.20x |
| 3 | XPL/USD | 43.064 | 0.02689 | +0.04% | 2.67x |
| 4 | ADA/USD | 41.701 | 0.12476 | +0.19% | 4.64x |
| 5 | MON/USD | 40.444 | 0.00689 | +0.15% | 0.83x |
| 6 | PEPE/USD | 39.923 | 3.652e-06 | -0.11% | 1.91x |
| 7 | ALGO/USD | 37.946 | 0.09319 | -0.34% | 0.48x |
| 8 | HBAR/USD | 36.146 | 0.0476 | +0.04% | 2.43x |
| 9 | DOT/USD | 34.787 | 0.5593 | +0.27% | 1.25x |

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

- Persisted scans: 4059; predictions: 38916; observations: 2455874.
- Matured sampled outcomes across 1/6/24/48h: 114975; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49192603597 · **Generation:** 4059 · **Legacy run:** 49192603597
**Main quote time:** 2026-12-14T01:41:20.676443+00:00 · **Legacy report time:** 2026-12-14T01:42:17.331921+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.9866 | 61.73 | -0.15% | 5.20x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.5173 | 59.06 | -0.10% | 1.44x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 3 | XPL/USD | 0.02689 | 58.25 | +0.04% | 2.67x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 4 | ADA/USD ⭐ | 0.12476 | 57.66 | +0.19% | 4.64x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | HBAR/USD | 0.0476 | 50.67 | +0.04% | 2.43x | STRONG 70/100 | HIGH 60/100 | Watch |
| 6 | PEPE/USD | 3.652e-06 | 48.52 | -0.11% | 1.91x | WEAK 44/100 | HIGH 66/100 | Watch |
| 7 | MON/USD | 0.00689 | 39.49 | +0.15% | 0.83x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 8 | DOT/USD ⭐ | 0.5593 | 38.66 | +0.27% | 1.25x | MODERATE 64/100 | HIGH 60/100 | Watch |
| 9 | ALGO/USD | 0.09319 | 31.07 | -0.34% | 0.48x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.12476 | 50.95 | +0.19% | 4.64x | 3203 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5592 | 39.06 | +0.27% | 1.25x | 8656 | MODERATE 65/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ADA/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
