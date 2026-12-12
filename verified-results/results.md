# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T05:05:59.278790+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48933731760
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1913107160d317eb8d22124db64e826c23586bbd (atomic ledger/results publication)
**Ledger generation:** 3868 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.0314 | 103.746 | 63.745 | +9.51% | +5.49% | 6.41x | 30.0 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ZEC/USD | 742.43 | 88.935 | 72.606 | +3.56% | +0.27% | 5.53x | 14.6 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | AVAX/USD | 5.928 | 80.875 | 66.465 | +4.37% | -0.12% | 11.95x | 5.1 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.58 | 72.792 | 58.625 | +0.55% | -0.17% | 2.73x | 0.4 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 22.473 | 72.490 | 64.510 | +2.77% | +0.59% | 1.50x | 7.6 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0479017 | 69.523 | 57.038 | +1.31% | -0.01% | 2.25x | 0.7 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1019 | 68.618 | 76.772 | +5.82% | -0.39% | 0.38x | 19.7 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | XBT/USD | 47629.9 | 65.389 | 65.388 | +1.49% | +0.00% | 1.00x | 0.0 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0398 | 62.294 | 45.654 | +0.25% | +0.33% | 6.36x | 2.5 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07077 | 60.684 | 63.036 | +5.44% | +0.40% | 0.57x | 12.7 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.7819 | 60.252 | 61.998 | +1.01% | +0.02% | 0.82x | 0.1 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 58.02 | 59.776 | 63.058 | +1.27% | -0.05% | 0.70x | 1.7 | 2026-12-12T05:05:50.359012+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 76.772 | 0.1019 | -0.39% | 0.38x |
| 2 | ZEC/USD | 72.606 | 742.43 | +0.27% | 5.53x |
| 3 | AVAX/USD | 66.465 | 5.928 | -0.12% | 11.95x |
| 4 | XBT/USD | 65.388 | 47629.9 | +0.00% | 1.00x |
| 5 | VVV/USD | 64.510 | 22.473 | +0.59% | 1.50x |
| 6 | RIVER/USD | 63.745 | 1.0314 | +5.49% | 6.41x |
| 7 | SOL/USD | 63.058 | 58.02 | -0.05% | 0.70x |
| 8 | SYRUP/USD | 63.036 | 0.07077 | +0.40% | 0.57x |
| 9 | XRP/USD | 61.998 | 0.7819 | +0.02% | 0.82x |
| 10 | NEAR/USD | 58.625 | 2.58 | -0.17% | 2.73x |
| 11 | XDG/USD | 57.038 | 0.0479017 | -0.01% | 2.25x |
| 12 | NIGHT/USD | 45.654 | 0.0398 | +0.33% | 6.36x |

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

- Persisted scans: 3868; predictions: 36653; observations: 2340953.
- Matured sampled outcomes across 1/6/24/48h: 105732; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 772 (sampled only; not a success-rate estimate).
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

**Writer:** 48933731760 · **Generation:** 3868 · **Legacy run:** 48933731760
**Main quote time:** 2026-12-12T05:05:59.278790+00:00 · **Legacy report time:** 2026-12-12T05:06:50.157886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.0314 | 103.75 | +5.49% | 6.41x | STRONG 95/100 | VERY_HIGH 82/100 | Watch |
| 2 | ZEC/USD ⭐ | 742.43 | 88.94 | +0.27% | 5.53x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | AVAX/USD | 5.928 | 80.88 | -0.12% | 11.95x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.58 | 72.79 | -0.17% | 2.73x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD ⭐ | 22.473 | 72.49 | +0.59% | 1.50x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD | 0.0479017 | 69.52 | -0.01% | 2.25x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.1019 | 68.62 | -0.39% | 0.38x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | XBT/USD | 47629.9 | 65.39 | +0.00% | 1.00x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD | 0.0398 | 62.29 | +0.33% | 6.36x | STRONG 86/100 | HIGH 55/100 | Watch |
| 10 | SYRUP/USD | 0.07077 | 60.68 | +0.40% | 0.57x | MODERATE 55/100 | EXTREME 88/100 | Do nothing |
| 11 | XRP/USD | 0.7819 | 60.25 | +0.02% | 0.82x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 58.02 | 59.78 | -0.05% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 740.39 | 90.59 | +0.27% | 5.53x | 26264 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 22.473 | 74.67 | +0.59% | 1.50x | 8210 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
