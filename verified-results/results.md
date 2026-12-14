# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T02:58:11.565943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49201046931
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d1010ff896b698bdb972700f0ecff7c743c3812 (atomic ledger/results publication)
**Ledger generation:** 4064 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0412 | 75.423 | 64.637 | +7.26% | +2.71% | 0.72x | 29.3 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | TIA/USD | 0.2443 | 63.835 | 51.681 | +3.82% | -0.57% | 38.72x | 12.3 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78846 | 62.742 | 57.569 | +0.44% | -0.43% | 1.73x | 1.0 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09477 | 62.626 | 50.922 | +1.96% | +0.36% | 1.99x | 8.4 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.048268 | 59.222 | 44.614 | +0.84% | -0.08% | 6.11x | 1.2 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.28563 | 58.806 | 43.133 | +1.08% | +0.13% | 2.70x | 3.7 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1481.74 | 53.808 | 60.970 | +0.86% | +0.03% | 0.27x | 0.1 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 40.41 | 53.574 | 57.113 | +0.97% | +0.30% | 0.50x | 5.0 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5378 | 53.404 | 61.094 | +1.26% | -1.01% | 0.74x | 5.5 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | XBT/USD | 47699.1 | 51.158 | 56.882 | +0.27% | -0.21% | 0.53x | 0.0 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 57.77 | 49.526 | 58.278 | +0.59% | -0.38% | 0.31x | 1.7 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ENA/USD | 0.1048 | 47.842 | 55.726 | +4.07% | -1.05% | 0.73x | 19.2 | 2026-12-14T02:58:02.850890+00:00 | Not calibrated | WEAK 24/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 64.637 | 0.0412 | +2.71% | 0.72x |
| 2 | NEAR/USD | 61.094 | 2.5378 | -1.01% | 0.74x |
| 3 | ETH/USD | 60.970 | 1481.74 | +0.03% | 0.27x |
| 4 | SOL/USD | 58.278 | 57.77 | -0.38% | 0.31x |
| 5 | XRP/USD | 57.569 | 0.78846 | -0.43% | 1.73x |
| 6 | LTC/USD | 57.113 | 40.41 | +0.30% | 0.50x |
| 7 | XBT/USD | 56.882 | 47699.1 | -0.21% | 0.53x |
| 8 | ENA/USD | 55.726 | 0.1048 | -1.05% | 0.73x |
| 9 | TIA/USD | 51.681 | 0.2443 | -0.57% | 38.72x |
| 10 | ALGO/USD | 50.922 | 0.09477 | +0.36% | 1.99x |
| 11 | XDG/USD | 44.614 | 0.048268 | -0.08% | 6.11x |
| 12 | LINK/USD | 43.133 | 7.28563 | +0.13% | 2.70x |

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

- Persisted scans: 4064; predictions: 38966; observations: 2458884.
- Matured sampled outcomes across 1/6/24/48h: 115228; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49201046931 · **Generation:** 4064 · **Legacy run:** 49201046931
**Main quote time:** 2026-12-14T02:58:11.565943+00:00 · **Legacy report time:** 2026-12-14T02:58:52.777667+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0412 | 75.42 | +2.71% | 0.72x | MODERATE 58/100 | EXTREME 87/100 | Do nothing |
| 2 | TIA/USD | 0.2443 | 63.84 | -0.57% | 38.72x | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 3 | XRP/USD | 0.78846 | 62.74 | -0.43% | 1.73x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09477 | 62.63 | +0.36% | 1.99x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD | 0.048268 | 59.22 | -0.08% | 6.11x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 7.28563 | 58.81 | +0.13% | 2.70x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1481.74 | 53.81 | +0.03% | 0.27x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 40.41 | 53.57 | +0.30% | 0.50x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | NEAR/USD | 2.5378 | 53.40 | -1.01% | 0.74x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | XBT/USD | 47699.1 | 51.16 | -0.21% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 57.77 | 49.53 | -0.38% | 0.31x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ENA/USD | 0.1048 | 47.84 | -1.05% | 0.73x | WEAK 24/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09481 | 60.28 | +0.36% | 1.99x | 4619 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
