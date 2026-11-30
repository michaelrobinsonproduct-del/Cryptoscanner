# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:13:21.106725+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46425366392
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e4dded44b1e04da9ded5a8e185e9c9733722fc3c (atomic ledger/results publication)
**Ledger generation:** 2448 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01662 | 78.387 | 70.055 | +5.99% | -0.18% | 1.92x | 6.0 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0580942 | 70.452 | 60.959 | +1.14% | -0.39% | 2.14x | 4.1 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 770.44 | 66.517 | 72.506 | +2.67% | -0.48% | 0.64x | 2.3 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.08048 | 66.116 | 68.743 | +11.38% | -0.30% | 0.89x | 23.6 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04927 | 61.048 | 65.104 | +5.17% | +0.75% | 0.22x | 10.2 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.07285 | 59.998 | 63.792 | +6.03% | -0.22% | 0.73x | 19.2 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.94034 | 58.914 | 56.880 | +0.28% | -0.34% | 1.37x | 0.1 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | FUN/USD | 0.0118 | 56.961 | 60.162 | +4.52% | -0.84% | 1.10x | 8.5 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.495e-06 | 55.506 | 44.765 | +0.69% | -0.85% | 3.06x | 5.7 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ICP/USD | 1.945 | 51.516 | 40.846 | +1.41% | -0.87% | 44.46x | 5.1 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9844 | 50.219 | 59.834 | +1.03% | -0.61% | 0.34x | 4.7 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.123014 | 48.262 | 49.862 | +0.82% | -0.23% | 0.96x | 3.3 | 2026-11-30T13:13:14.761268+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 72.506 | 770.44 | -0.48% | 0.64x |
| 2 | 2Z/USD | 70.055 | 0.01662 | -0.18% | 1.92x |
| 3 | USELESS/USD | 68.743 | 0.08048 | -0.30% | 0.89x |
| 4 | SKY/USD | 65.104 | 0.04927 | +0.75% | 0.22x |
| 5 | SYRUP/USD | 63.792 | 0.07285 | -0.22% | 0.73x |
| 6 | XDG/USD | 60.959 | 0.0580942 | -0.39% | 2.14x |
| 7 | FUN/USD | 60.162 | 0.0118 | -0.84% | 1.10x |
| 8 | NEAR/USD | 59.834 | 2.9844 | -0.61% | 0.34x |
| 9 | XRP/USD | 56.880 | 0.94034 | -0.34% | 1.37x |
| 10 | XLM/USD | 49.862 | 0.123014 | -0.23% | 0.96x |
| 11 | PEPE/USD | 44.765 | 3.495e-06 | -0.85% | 3.06x |
| 12 | ICP/USD | 40.846 | 1.945 | -0.87% | 44.46x |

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

- Persisted scans: 2448; predictions: 21719; observations: 1483238.
- Matured sampled outcomes across 1/6/24/48h: 56088; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46425366392 · **Generation:** 2448 · **Legacy run:** 46425366392
**Main quote time:** 2026-11-30T13:13:21.106725+00:00 · **Legacy report time:** 2026-11-30T13:14:26.899418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD | 0.01662 | 78.39 | -0.18% | 1.92x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 2 | XDG/USD | 0.0580942 | 70.45 | -0.39% | 2.14x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 770.44 | 66.52 | -0.48% | 0.64x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 4 | USELESS/USD | 0.08048 | 66.12 | -0.30% | 0.89x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 5 | SKY/USD | 0.04927 | 61.05 | +0.75% | 0.22x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 6 | SYRUP/USD | 0.07285 | 60.00 | -0.22% | 0.73x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 7 | XRP/USD | 0.94034 | 58.91 | -0.34% | 1.37x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | FUN/USD | 0.0118 | 56.96 | -0.84% | 1.10x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 9 | PEPE/USD | 3.495e-06 | 55.51 | -0.85% | 3.06x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | ICP/USD | 1.945 | 51.52 | -0.87% | 44.46x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | NEAR/USD | 2.9844 | 50.22 | -0.61% | 0.34x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.123014 | 48.26 | -0.23% | 0.96x | WEAK 29/100 | HIGH 68/100 | Do nothing |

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
