# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T23:22:31.479252+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50693373659
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8a661889dd3a4925578758d94bcfaf484f8178c4 (atomic ledger/results publication)
**Ledger generation:** 4827 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.1 | 116.627 | 96.295 | +8.84% | +1.07% | 2.72x | 7.4 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04105 | 78.522 | 78.521 | +5.23% | +0.24% | 0.88x | 2.4 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | APR/USD | 0.02291 | 73.904 | 71.905 | +8.42% | +1.06% | 0.67x | 8.7 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8004 | 61.641 | 68.269 | +5.70% | +0.15% | 0.26x | 11.3 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XMR/USD | 381.49 | 54.548 | 52.918 | +0.30% | -0.20% | 1.26x | 8.4 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10648 | 52.994 | 63.702 | +1.91% | -0.47% | 0.16x | 9.4 | 2026-12-20T23:22:27.573774+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.295 | 31.1 | +1.07% | 2.72x |
| 2 | NIGHT/USD | 78.521 | 0.04105 | +0.24% | 0.88x |
| 3 | APR/USD | 71.905 | 0.02291 | +1.06% | 0.67x |
| 4 | PIEVERSE/USD | 68.269 | 3.8004 | +0.15% | 0.26x |
| 5 | ALGO/USD | 63.702 | 0.10648 | -0.47% | 0.16x |
| 6 | XMR/USD | 52.918 | 381.49 | -0.20% | 1.26x |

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

- Persisted scans: 4827; predictions: 47487; observations: 2916631.
- Matured sampled outcomes across 1/6/24/48h: 140416; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50693373659 · **Generation:** 4827 · **Legacy run:** 50693373659
**Main quote time:** 2026-12-20T23:22:31.479252+00:00 · **Legacy report time:** 2026-12-20T23:23:14.084398+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.1 | 116.63 | +1.07% | 2.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04105 | 78.52 | +0.24% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | APR/USD | 0.02291 | 73.90 | +1.06% | 0.67x | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 4 | PIEVERSE/USD | 3.8004 | 61.64 | +0.15% | 0.26x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 5 | XMR/USD | 381.49 | 54.55 | -0.20% | 1.26x | WEAK 37/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.10648 | 52.99 | -0.47% | 0.16x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.1 | 95.06 | +1.07% | 2.72x | 14872 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
