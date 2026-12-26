# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T06:41:23.177932+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51909923730
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 870048139e9b5145966c85798cce02349ca97077 (atomic ledger/results publication)
**Ledger generation:** 5449 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09103 | 64.328 | 57.389 | +2.62% | +0.36% | 1.51x | 3.3 | 2026-12-26T06:41:18.440219+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00909 | 62.530 | 65.075 | +5.70% | -0.66% | 1.07x | 11.0 | 2026-12-26T06:41:18.440219+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | STRK/USD | 0.06328 | 53.233 | 46.184 | +1.25% | +0.65% | 1.38x | 6.3 | 2026-12-26T06:41:18.440219+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2638 | 50.706 | 46.980 | +0.31% | -0.18% | 1.46x | 4.0 | 2026-12-26T06:41:18.440219+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CAP/USD | 0.106322 | 42.998 | 49.062 | +1.47% | +0.63% | 0.08x | 0.8 | 2026-12-26T06:41:18.440219+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 65.075 | 0.00909 | -0.66% | 1.07x |
| 2 | CC/USD | 57.389 | 0.09103 | +0.36% | 1.51x |
| 3 | CAP/USD | 49.062 | 0.106322 | +0.63% | 0.08x |
| 4 | NEAR/USD | 46.980 | 2.2638 | -0.18% | 1.46x |
| 5 | STRK/USD | 46.184 | 0.06328 | +0.65% | 1.38x |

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

- Persisted scans: 5449; predictions: 52914; observations: 3290557.
- Matured sampled outcomes across 1/6/24/48h: 158770; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51909923730 · **Generation:** 5449 · **Legacy run:** 51909923730
**Main quote time:** 2026-12-26T06:41:23.177932+00:00 · **Legacy report time:** 2026-12-26T06:41:49.390042+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09103 | 64.33 | +0.36% | 1.51x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD | 0.00909 | 62.53 | -0.66% | 1.07x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 3 | STRK/USD ⭐ | 0.06328 | 53.23 | +0.65% | 1.38x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.2638 | 50.71 | -0.18% | 1.46x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 5 | CAP/USD | 0.106322 | 43.00 | +0.63% | 0.08x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09103 | 75.76 | +0.36% | 1.51x | 10555 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.0633 | 47.15 | +0.65% | 1.38x | 7531 | STRONG 74/100 | HIGH 61/100 | Watch |

**Same-run overlap:** CC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
