# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:24:16.748654+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52635571531
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6a4a75133b352510f38f0d53f810e2b013dc13b (atomic ledger/results publication)
**Ledger generation:** 5865 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.113 | 103.528 | 93.412 | +5.99% | +0.09% | 1.97x | 7.1 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 864.43 | 89.858 | 92.890 | +5.80% | -0.52% | 0.96x | 5.4 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05819 | 72.579 | 85.608 | +6.77% | -1.09% | 0.24x | 10.3 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | NEAR/USD | 2.2863 | 72.280 | 78.228 | +3.63% | -0.31% | 0.56x | 4.4 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TAO/USD | 178.4486 | 66.799 | 57.153 | +0.70% | +0.09% | 1.92x | 5.4 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1181 | 60.267 | 67.754 | +7.95% | -1.33% | 0.92x | 16.9 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 30/100 | EXTREME 90/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.396 | 50.460 | 53.912 | +2.80% | -0.23% | 0.77x | 5.7 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | XMR/USD | 395.22 | 46.902 | 47.600 | +0.51% | +0.33% | 0.76x | 0.3 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRX/USD | 0.28583 | 35.050 | 40.439 | +0.54% | +0.02% | 0.45x | 1.3 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XPL/USD | 0.0237 | 20.836 | 29.401 | +0.34% | +0.13% | 0.08x | 8.5 | 2026-12-29T23:24:09.939068+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.412 | 0.113 | +0.09% | 1.97x |
| 2 | ZEC/USD | 92.890 | 864.43 | -0.52% | 0.96x |
| 3 | STRK/USD | 85.608 | 0.05819 | -1.09% | 0.24x |
| 4 | NEAR/USD | 78.228 | 2.2863 | -0.31% | 0.56x |
| 5 | WIF/USD | 67.754 | 0.1181 | -1.33% | 0.92x |
| 6 | TAO/USD | 57.153 | 178.4486 | +0.09% | 1.92x |
| 7 | PEARL/USD | 53.912 | 1.396 | -0.23% | 0.77x |
| 8 | XMR/USD | 47.600 | 395.22 | +0.33% | 0.76x |
| 9 | TRX/USD | 40.439 | 0.28583 | +0.02% | 0.45x |
| 10 | XPL/USD | 29.401 | 0.0237 | +0.13% | 0.08x |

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

- Persisted scans: 5865; predictions: 56425; observations: 3541921.
- Matured sampled outcomes across 1/6/24/48h: 171908; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52635571531 · **Generation:** 5865 · **Legacy run:** 52635571531
**Main quote time:** 2026-12-29T23:24:16.748654+00:00 · **Legacy report time:** 2026-12-29T23:24:57.898212+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.113 | 103.53 | +0.09% | 1.97x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 864.43 | 89.86 | -0.52% | 0.96x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.05819 | 72.58 | -1.09% | 0.24x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 4 | NEAR/USD | 2.2863 | 72.28 | -0.31% | 0.56x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | TAO/USD | 178.4486 | 66.80 | +0.09% | 1.92x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | WIF/USD | 0.1181 | 60.27 | -1.33% | 0.92x | WEAK 30/100 | EXTREME 90/100 | Do nothing |
| 7 | PEARL/USD | 1.396 | 50.46 | -0.23% | 0.77x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | XMR/USD | 395.22 | 46.90 | +0.33% | 0.76x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | TRX/USD | 0.28583 | 35.05 | +0.02% | 0.45x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 10 | XPL/USD | 0.0237 | 20.84 | +0.13% | 0.08x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11292 | 91.73 | +0.09% | 1.97x | 12378 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
