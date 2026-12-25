# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T14:01:08.874620+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51795567603
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** edac690749714d7fe81915e8975848447e0d326b (atomic ledger/results publication)
**Ledger generation:** 5383 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.71243 | 81.046 | 81.946 | +8.23% | +0.21% | 0.80x | 13.2 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XMR/USD | 385.59 | 67.368 | 53.325 | +0.37% | -0.19% | 2.69x | 8.6 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03828 | 67.240 | 76.548 | +5.43% | -0.21% | 0.17x | 2.6 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CAP/USD | 0.10026 | 66.696 | 67.348 | +4.60% | +0.33% | 0.77x | 0.6 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SOL/USD | 61.62 | 61.588 | 59.108 | +0.70% | +0.28% | 1.11x | 1.6 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02335 | 61.364 | 64.542 | +6.91% | +0.43% | 0.47x | 25.9 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | BAT/USD | 0.06788 | 60.086 | 68.269 | +8.38% | -0.43% | 0.39x | 20.6 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1588.34 | 59.691 | 67.498 | +1.79% | +0.30% | 0.07x | 0.1 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5923 | 58.524 | 64.957 | +1.54% | +0.49% | 0.11x | 1.7 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 49743.6 | 55.624 | 62.969 | +1.14% | +0.28% | 0.13x | 0.0 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.81874 | 54.272 | 61.497 | +1.02% | +0.40% | 0.08x | 1.3 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0504405 | 54.095 | 58.484 | +0.53% | +0.32% | 0.40x | 0.4 | 2026-12-25T14:01:01.009265+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 81.946 | 0.71243 | +0.21% | 0.80x |
| 2 | NIGHT/USD | 76.548 | 0.03828 | -0.21% | 0.17x |
| 3 | BAT/USD | 68.269 | 0.06788 | -0.43% | 0.39x |
| 4 | ETH/USD | 67.498 | 1588.34 | +0.30% | 0.07x |
| 5 | CAP/USD | 67.348 | 0.10026 | +0.33% | 0.77x |
| 6 | SUI/USD | 64.957 | 0.5923 | +0.49% | 0.11x |
| 7 | FIGHT/USD | 64.542 | 0.02335 | +0.43% | 0.47x |
| 8 | XBT/USD | 62.969 | 49743.6 | +0.28% | 0.13x |
| 9 | XRP/USD | 61.497 | 0.81874 | +0.40% | 0.08x |
| 10 | SOL/USD | 59.108 | 61.62 | +0.28% | 1.11x |
| 11 | XDG/USD | 58.484 | 0.0504405 | +0.32% | 0.40x |
| 12 | XMR/USD | 53.325 | 385.59 | -0.19% | 2.69x |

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

- Persisted scans: 5383; predictions: 52294; observations: 3250759.
- Matured sampled outcomes across 1/6/24/48h: 155688; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51795567603 · **Generation:** 5383 · **Legacy run:** 51795567603
**Main quote time:** 2026-12-25T14:01:08.874620+00:00 · **Legacy report time:** 2026-12-25T14:01:34.422722+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.71243 | 81.05 | +0.21% | 0.80x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 2 | XMR/USD | 385.59 | 67.37 | -0.19% | 2.69x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03828 | 67.24 | -0.21% | 0.17x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | CAP/USD | 0.10026 | 66.70 | +0.33% | 0.77x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 5 | SOL/USD | 61.62 | 61.59 | +0.28% | 1.11x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | FIGHT/USD | 0.02335 | 61.36 | +0.43% | 0.47x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 7 | BAT/USD | 0.06788 | 60.09 | -0.43% | 0.39x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 8 | ETH/USD | 1588.34 | 59.69 | +0.30% | 0.07x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5923 | 58.52 | +0.49% | 0.11x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 49743.6 | 55.62 | +0.28% | 0.13x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.81874 | 54.27 | +0.40% | 0.08x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0504405 | 54.10 | +0.32% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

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
