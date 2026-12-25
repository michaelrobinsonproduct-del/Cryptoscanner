# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T01:11:38.352770+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51698770715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec40329260d11fcdf98dc91956b722c380f179ff (atomic ledger/results publication)
**Ledger generation:** 5329 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5152 | 80.515 | 56.268 | +3.72% | +1.96% | 2.44x | 5.8 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.2588 | 72.315 | 56.074 | +0.63% | +0.25% | 3.61x | 6.6 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49425.8 | 68.726 | 58.446 | +0.49% | +0.33% | 1.86x | 0.0 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1564.91 | 61.709 | 56.987 | +0.29% | +0.42% | 1.26x | 0.1 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 4.4875 | 56.541 | 42.298 | +0.86% | +0.93% | 1.96x | 5.3 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.46 | 56.490 | 57.275 | +0.44% | +0.34% | 0.75x | 1.6 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.81355 | 55.585 | 57.317 | +0.38% | +0.32% | 0.67x | 0.7 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.0366 | 53.293 | 41.558 | +0.80% | +0.58% | 1.89x | 24.6 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003241 | 50.018 | 54.487 | +1.79% | +0.84% | 0.13x | 15.5 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.95255 | 48.123 | 53.787 | +0.38% | +0.24% | 0.31x | 7.0 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CC/USD | 0.08319 | 44.635 | 40.954 | +0.84% | +0.54% | 1.10x | 1.2 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 12 | QNT/USD | 120.06 | 40.100 | 45.198 | +0.76% | +0.42% | 0.28x | 7.5 | 2026-12-25T01:11:28.011789+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 58.446 | 49425.8 | +0.33% | 1.86x |
| 2 | XRP/USD | 57.317 | 0.81355 | +0.32% | 0.67x |
| 3 | SOL/USD | 57.275 | 61.46 | +0.34% | 0.75x |
| 4 | ETH/USD | 56.987 | 1564.91 | +0.42% | 1.26x |
| 5 | ANTS/USD | 56.268 | 0.5152 | +1.96% | 2.44x |
| 6 | NEAR/USD | 56.074 | 2.2588 | +0.25% | 3.61x |
| 7 | PUMP/USD | 54.487 | 0.003241 | +0.84% | 0.13x |
| 8 | LINK/USD | 53.787 | 7.95255 | +0.24% | 0.31x |
| 9 | QNT/USD | 45.198 | 120.06 | +0.42% | 0.28x |
| 10 | UNI/USD | 42.298 | 4.4875 | +0.93% | 1.96x |
| 11 | NIGHT/USD | 41.558 | 0.0366 | +0.58% | 1.89x |
| 12 | CC/USD | 40.954 | 0.08319 | +0.54% | 1.10x |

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

- Persisted scans: 5329; predictions: 51662; observations: 3218197.
- Matured sampled outcomes across 1/6/24/48h: 153545; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51698770715 · **Generation:** 5329 · **Legacy run:** 51698770715
**Main quote time:** 2026-12-25T01:11:38.352770+00:00 · **Legacy report time:** 2026-12-25T01:12:05.357337+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5152 | 80.51 | +1.96% | 2.44x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2588 | 72.32 | +0.25% | 3.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49425.8 | 68.73 | +0.33% | 1.86x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1564.91 | 61.71 | +0.42% | 1.26x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.4875 | 56.54 | +0.93% | 1.96x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 61.46 | 56.49 | +0.34% | 0.75x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD | 0.81355 | 55.59 | +0.32% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD ⭐ | 0.0366 | 53.29 | +0.58% | 1.89x | STRONG 72/100 | HIGH 67/100 | Watch |
| 9 | PUMP/USD | 0.003241 | 50.02 | +0.84% | 0.13x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.95255 | 48.12 | +0.24% | 0.31x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | CC/USD ⭐ | 0.08319 | 44.64 | +0.54% | 1.10x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 12 | QNT/USD | 120.06 | 40.10 | +0.42% | 0.28x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49418.6 | 62.15 | +0.33% | 1.86x | 165516 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03666 | 59.36 | +0.58% | 1.89x | 18910 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1564.99 | 57.70 | +0.42% | 1.26x | 53831 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2588 | 56.78 | +0.25% | 3.61x | 10531 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD | 384.77 | 45.70 | +0.23% | 1.25x | 9523 | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | CC/USD ⭐ | 0.08319 | 42.85 | +0.54% | 1.10x | 6637 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NEAR/USD, XBT/USD, ETH/USD, NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
