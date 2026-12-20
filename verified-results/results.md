# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T20:39:08.084387+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50676075689
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cd908c0575a4b88a4a9109d2280b2f52ab90dbc2 (atomic ledger/results publication)
**Ledger generation:** 4815 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04081 | 83.541 | 72.495 | +4.61% | -0.15% | 2.18x | 4.9 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PROS/USD | 0.6595 | 80.534 | 71.562 | +9.84% | -1.07% | 2.43x | 12.1 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.9 | 79.310 | 67.634 | +2.12% | -0.66% | 15.08x | 4.4 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8637 | 78.615 | 74.127 | +7.46% | -0.17% | 1.54x | 9.8 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11163 | 73.640 | 86.395 | +6.84% | -2.21% | 0.83x | 11.7 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.5413 | 62.241 | 63.691 | +5.39% | +0.20% | 0.76x | 16.2 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XMR/USD | 386.61 | 60.900 | 63.049 | +1.65% | -0.37% | 0.97x | 7.0 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | GEN/USD | 0.0249 | 38.228 | 43.691 | +3.97% | -0.04% | 0.47x | 32.2 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | WEAK 14/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.133904 | 33.722 | 41.556 | +0.25% | -0.36% | 0.39x | 5.8 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ZBCN/USD | 0.001483 | 32.143 | 17.143 | +0.47% | +0.00% | 7.05x | 33.8 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | AERO/USD | 0.4161 | 27.892 | 26.238 | +0.27% | -0.57% | 1.45x | 16.8 | 2026-12-20T20:38:59.750582+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.395 | 0.11163 | -2.21% | 0.83x |
| 2 | PIEVERSE/USD | 74.127 | 3.8637 | -0.17% | 1.54x |
| 3 | NIGHT/USD | 72.495 | 0.04081 | -0.15% | 2.18x |
| 4 | PROS/USD | 71.562 | 0.6595 | -1.07% | 2.43x |
| 5 | HYPE/USD | 67.634 | 67.9 | -0.66% | 15.08x |
| 6 | PEARL/USD | 63.691 | 1.5413 | +0.20% | 0.76x |
| 7 | XMR/USD | 63.049 | 386.61 | -0.37% | 0.97x |
| 8 | GEN/USD | 43.691 | 0.0249 | -0.04% | 0.47x |
| 9 | ADA/USD | 41.556 | 0.133904 | -0.36% | 0.39x |
| 10 | AERO/USD | 26.238 | 0.4161 | -0.57% | 1.45x |
| 11 | ZBCN/USD | 17.143 | 0.001483 | +0.00% | 7.05x |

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

- Persisted scans: 4815; predictions: 47372; observations: 2909391.
- Matured sampled outcomes across 1/6/24/48h: 139944; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50676075689 · **Generation:** 4815 · **Legacy run:** 50676075689
**Main quote time:** 2026-12-20T20:39:08.084387+00:00 · **Legacy report time:** 2026-12-20T20:39:41.960958+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04081 | 83.54 | -0.15% | 2.18x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | PROS/USD | 0.6595 | 80.53 | -1.07% | 2.43x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 67.9 | 79.31 | -0.66% | 15.08x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | PIEVERSE/USD | 3.8637 | 78.61 | -0.17% | 1.54x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 5 | ALGO/USD | 0.11163 | 73.64 | -2.21% | 0.83x | WEAK 37/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | PEARL/USD | 1.5413 | 62.24 | +0.20% | 0.76x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 7 | XMR/USD | 386.61 | 60.90 | -0.37% | 0.97x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | GEN/USD | 0.0249 | 38.23 | -0.04% | 0.47x | WEAK 14/100 | EXTREME 93/100 | Do nothing |
| 9 | ADA/USD | 0.133904 | 33.72 | -0.36% | 0.39x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ZBCN/USD | 0.001483 | 32.14 | +0.00% | 7.05x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 11 | AERO/USD | 0.4161 | 27.89 | -0.57% | 1.45x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.128 | 94.05 | +0.35% | 4.16x | 14569 | STRONG 97/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
