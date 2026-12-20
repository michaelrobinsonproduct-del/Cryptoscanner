# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T00:57:16.497615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50561458881
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 56ac3d219cd25d86d8f6abe8a9f40c41f712c4b0 (atomic ledger/results publication)
**Ledger generation:** 4733 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.737 | 73.886 | 69.790 | +4.07% | +0.32% | 1.25x | 6.7 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4312 | 62.247 | 49.276 | +0.32% | -0.41% | 8.15x | 5.3 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 67 | 56.678 | 59.623 | +0.77% | +0.24% | 0.59x | 1.5 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1564 | 41.434 | 40.066 | +1.69% | -0.26% | 1.26x | 6.4 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.674 | 35.187 | 32.599 | +0.84% | +0.04% | 1.24x | 9.1 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5976 | 32.713 | 34.306 | +0.42% | -0.03% | 0.86x | 3.3 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002922 | 31.320 | 38.156 | +0.76% | -0.10% | 0.37x | 10.3 | 2026-12-20T00:57:08.129949+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 69.790 | 29.737 | +0.32% | 1.25x |
| 2 | HYPE/USD | 59.623 | 67 | +0.24% | 0.59x |
| 3 | NEAR/USD | 49.276 | 2.4312 | -0.41% | 8.15x |
| 4 | PONS/USD | 40.066 | 0.1564 | -0.26% | 1.26x |
| 5 | PUMP/USD | 38.156 | 0.002922 | -0.10% | 0.37x |
| 6 | DOT/USD | 34.306 | 0.5976 | -0.03% | 0.86x |
| 7 | DCR/USD | 32.599 | 7.674 | +0.04% | 1.24x |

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

- Persisted scans: 4733; predictions: 46644; observations: 2859977.
- Matured sampled outcomes across 1/6/24/48h: 137470; gap abstentions: 45158. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50561458881 · **Generation:** 4733 · **Legacy run:** 50561458881
**Main quote time:** 2026-12-20T00:57:16.497615+00:00 · **Legacy report time:** 2026-12-20T00:57:56.940138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.737 | 73.89 | +0.32% | 1.25x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.4312 | 62.25 | -0.41% | 8.15x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 67 | 56.68 | +0.24% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | PONS/USD | 0.1564 | 41.43 | -0.26% | 1.26x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | DCR/USD | 7.674 | 35.19 | +0.04% | 1.24x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 6 | DOT/USD | 0.5976 | 32.71 | -0.03% | 0.86x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | PUMP/USD | 0.002922 | 31.32 | -0.10% | 0.37x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.723 | 80.96 | +0.32% | 1.25x | 6743 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
