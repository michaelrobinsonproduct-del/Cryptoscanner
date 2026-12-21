# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T04:42:40.048423+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50729043441
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f759d3b670befbf5f9fb2cb5f179c0a7681c5df0 (atomic ledger/results publication)
**Ledger generation:** 4846 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.056 | 87.204 | 71.519 | +4.01% | +2.56% | 1.29x | 19.6 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 67.43 | 73.364 | 56.655 | +0.34% | +0.34% | 2.72x | 1.5 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ONDO/USD | 0.18947 | 67.318 | 47.477 | +0.76% | +0.97% | 4.45x | 14.8 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3293 | 62.661 | 49.075 | +0.46% | -0.05% | 2.38x | 5.6 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1258 | 58.007 | 45.576 | +0.56% | +0.16% | 2.16x | 7.9 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PONS/USD | 0.156 | 51.616 | 38.216 | +1.83% | -0.32% | 3.29x | 12.8 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | DCR/USD | 7.498 | 29.499 | 33.216 | +0.74% | +0.13% | 0.56x | 5.3 | 2026-12-21T04:42:35.116165+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 71.519 | 0.056 | +2.56% | 1.29x |
| 2 | HYPE/USD | 56.655 | 67.43 | +0.34% | 2.72x |
| 3 | NEAR/USD | 49.075 | 2.3293 | -0.05% | 2.38x |
| 4 | ONDO/USD | 47.477 | 0.18947 | +0.97% | 4.45x |
| 5 | ENA/USD | 45.576 | 0.1258 | +0.16% | 2.16x |
| 6 | PONS/USD | 38.216 | 0.156 | -0.32% | 3.29x |
| 7 | DCR/USD | 33.216 | 7.498 | +0.13% | 0.56x |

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

- Persisted scans: 4846; predictions: 47586; observations: 2928105.
- Matured sampled outcomes across 1/6/24/48h: 140618; gap abstentions: 46681. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50729043441 · **Generation:** 4846 · **Legacy run:** 50729043441
**Main quote time:** 2026-12-21T04:42:40.048423+00:00 · **Legacy report time:** 2026-12-21T04:43:23.615484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.056 | 87.20 | +2.56% | 1.29x | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 67.43 | 73.36 | +0.34% | 2.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD ⭐ | 0.18947 | 67.32 | +0.97% | 4.45x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 4 | NEAR/USD | 2.3293 | 62.66 | -0.05% | 2.38x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1258 | 58.01 | +0.16% | 2.16x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | PONS/USD | 0.156 | 51.62 | -0.32% | 3.29x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 7 | DCR/USD | 7.498 | 29.50 | +0.13% | 0.56x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.056 | 92.78 | +2.56% | 1.29x | 9845 | STRONG 81/100 | HIGH 67/100 | Watch |
| 2 | HYPE/USD ⭐ | 67.52 | 56.75 | +0.34% | 2.72x | 9067 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD ⭐ | 0.18947 | 53.71 | +0.97% | 4.45x | 15174 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1258 | 43.22 | +0.16% | 2.16x | 5927 | STRONG 72/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD, HYPE/USD, ONDO/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
