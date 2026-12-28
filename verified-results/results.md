# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:02:45.696171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52373272532
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 34c3bdd13dab3d388d6fa7c33b596c31ff7ee4be (atomic ledger/results publication)
**Ledger generation:** 5704 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 801.26 | 73.277 | 56.817 | +0.78% | +0.45% | 2.42x | 7.2 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00916 | 59.143 | 57.257 | +4.33% | +1.22% | 0.58x | 21.9 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10435 | 56.606 | 50.389 | +2.09% | -0.42% | 1.83x | 13.4 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.0395 | 53.843 | 44.479 | +0.82% | +0.46% | 1.71x | 10.1 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.3861 | 47.446 | 51.743 | +4.14% | -0.24% | 0.69x | 19.5 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.365 | 38.029 | 44.854 | +1.55% | +0.26% | 0.19x | 3.7 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71933 | 31.402 | 33.175 | +0.90% | -0.12% | 0.88x | 33.0 | 2026-12-28T20:02:41.923575+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 57.257 | 0.00916 | +1.22% | 0.58x |
| 2 | ZEC/USD | 56.817 | 801.26 | +0.45% | 2.42x |
| 3 | RIVER/USD | 51.743 | 1.3861 | -0.24% | 0.69x |
| 4 | ALGO/USD | 50.389 | 0.10435 | -0.42% | 1.83x |
| 5 | PEARL/USD | 44.854 | 1.365 | +0.26% | 0.19x |
| 6 | NIGHT/USD | 44.479 | 0.0395 | +0.46% | 1.71x |
| 7 | DGAI/USD | 33.175 | 0.71933 | -0.12% | 0.88x |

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

- Persisted scans: 5704; predictions: 54671; observations: 3444548.
- Matured sampled outcomes across 1/6/24/48h: 166968; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52373272532 · **Generation:** 5704 · **Legacy run:** 52373272532
**Main quote time:** 2026-12-28T20:02:45.696171+00:00 · **Legacy report time:** 2026-12-28T20:03:19.419974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 801.26 | 73.28 | +0.45% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00916 | 59.14 | +1.22% | 0.58x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD | 0.10435 | 56.61 | -0.42% | 1.83x | WEAK 43/100 | HIGH 67/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.0395 | 53.84 | +0.46% | 1.71x | STRONG 77/100 | HIGH 61/100 | Consider small entry |
| 5 | RIVER/USD | 1.3861 | 47.45 | -0.24% | 0.69x | WEAK 24/100 | EXTREME 87/100 | Do nothing |
| 6 | PEARL/USD | 1.365 | 38.03 | +0.26% | 0.19x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | DGAI/USD | 0.71933 | 31.40 | -0.12% | 0.88x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.735 | 94.01 | +1.27% | 1.82x | 10532 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 801.87 | 57.55 | +0.45% | 2.42x | 27397 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03957 | 46.46 | +0.46% | 1.71x | 28812 | STRONG 73/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ZEC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
