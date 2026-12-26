# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T10:25:51.897605+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51933761490
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5a6d4a607ef71f5733be9bb0162863269eafcc2b (atomic ledger/results publication)
**Ledger generation:** 5465 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00919 | 57.938 | 59.457 | +6.86% | -0.33% | 1.01x | 32.6 | 2026-12-26T10:25:48.629838+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.09196 | 56.065 | 62.098 | +3.66% | +0.27% | 0.26x | 6.5 | 2026-12-26T10:25:48.629838+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CAP/USD | 0.107462 | 48.918 | 56.156 | +2.56% | +0.06% | 0.24x | 2.0 | 2026-12-26T10:25:48.629838+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72055 | 47.593 | 49.288 | +2.17% | -0.40% | 1.03x | 19.3 | 2026-12-26T10:25:48.629838+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | W/USD | 0.006395 | 34.369 | 28.046 | +0.63% | -0.17% | 1.72x | 14.1 | 2026-12-26T10:25:48.629838+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 62.098 | 0.09196 | +0.27% | 0.26x |
| 2 | FUN/USD | 59.457 | 0.00919 | -0.33% | 1.01x |
| 3 | CAP/USD | 56.156 | 0.107462 | +0.06% | 0.24x |
| 4 | DGAI/USD | 49.288 | 0.72055 | -0.40% | 1.03x |
| 5 | W/USD | 28.046 | 0.006395 | -0.17% | 1.72x |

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

- Persisted scans: 5465; predictions: 52982; observations: 3300204.
- Matured sampled outcomes across 1/6/24/48h: 159337; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51933761490 · **Generation:** 5465 · **Legacy run:** 51933761490
**Main quote time:** 2026-12-26T10:25:51.897605+00:00 · **Legacy report time:** 2026-12-26T10:26:12.981955+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00919 | 57.94 | -0.33% | 1.01x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 2 | CC/USD | 0.09196 | 56.07 | +0.27% | 0.26x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 3 | CAP/USD | 0.107462 | 48.92 | +0.06% | 0.24x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.72055 | 47.59 | -0.40% | 1.03x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | W/USD | 0.006395 | 34.37 | -0.17% | 1.72x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
