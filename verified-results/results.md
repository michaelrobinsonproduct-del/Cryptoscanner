# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T00:57:30.428907+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48908564971
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45a33b4c9168c996d57642380e3126f9af9e5a3c (atomic ledger/results publication)
**Ledger generation:** 3849 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.106 | 76.918 | 57.841 | +1.09% | +0.82% | 24.17x | 6.3 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5747 | 60.606 | 56.791 | +0.34% | +0.26% | 1.25x | 1.2 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 47158.3 | 55.668 | 58.354 | +0.48% | -0.01% | 0.74x | 0.0 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SOL/USD | 57.45 | 51.966 | 56.084 | +0.28% | +0.19% | 0.49x | 1.7 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.669 | 45.664 | 48.695 | +2.58% | -0.03% | 0.71x | 13.2 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | BNB/USD | 446.81 | 37.233 | 37.587 | +0.29% | +0.01% | 0.96x | 1.6 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.703 | 32.220 | 37.925 | +0.40% | -0.09% | 0.47x | 1.8 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.02547 | 29.742 | 35.593 | +0.87% | +0.08% | 0.38x | 7.9 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | STBL/USD | 0.017821 | 21.291 | 21.493 | +0.46% | +1.27% | 0.35x | 25.8 | 2026-12-12T00:57:22.704618+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 58.354 | 47158.3 | -0.01% | 0.74x |
| 2 | VVV/USD | 57.841 | 22.106 | +0.82% | 24.17x |
| 3 | NEAR/USD | 56.791 | 2.5747 | +0.26% | 1.25x |
| 4 | SOL/USD | 56.084 | 57.45 | +0.19% | 0.49x |
| 5 | PEARL/USD | 48.695 | 1.669 | -0.03% | 0.71x |
| 6 | AVAX/USD | 37.925 | 5.703 | -0.09% | 0.47x |
| 7 | BNB/USD | 37.587 | 446.81 | +0.01% | 0.96x |
| 8 | XPL/USD | 35.593 | 0.02547 | +0.08% | 0.38x |
| 9 | STBL/USD | 21.493 | 0.017821 | +1.27% | 0.35x |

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

- Persisted scans: 3849; predictions: 36429; observations: 2329534.
- Matured sampled outcomes across 1/6/24/48h: 104941; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 763 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48908564971 · **Generation:** 3849 · **Legacy run:** 48908564971
**Main quote time:** 2026-12-12T00:57:30.428907+00:00 · **Legacy report time:** 2026-12-12T00:58:21.661662+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.106 | 76.92 | +0.82% | 24.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5747 | 60.61 | +0.26% | 1.25x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 47158.3 | 55.67 | -0.01% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SOL/USD | 57.45 | 51.97 | +0.19% | 0.49x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD | 1.669 | 45.66 | -0.03% | 0.71x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | BNB/USD | 446.81 | 37.23 | +0.01% | 0.96x | WEAK 39/100 | HIGH 67/100 | Watch |
| 7 | AVAX/USD | 5.703 | 32.22 | -0.09% | 0.47x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | XPL/USD | 0.02547 | 29.74 | +0.08% | 0.38x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 9 | STBL/USD | 0.017821 | 21.29 | +1.27% | 0.35x | WEAK 31/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.089 | 59.14 | +0.82% | 24.17x | 9857 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5751 | 53.38 | +0.26% | 1.25x | 13124 | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 339.19 | 46.40 | +0.17% | 2.25x | 12605 | MODERATE 58/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
