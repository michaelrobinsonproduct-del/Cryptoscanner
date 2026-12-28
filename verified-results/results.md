# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T01:31:04.515176+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52202007793
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9605de64811d5e047e758defa0cb9e0fa19c3065 (atomic ledger/results publication)
**Ledger generation:** 5624 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03938 | 50.924 | 47.794 | +0.51% | +0.05% | 1.29x | 2.5 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | MODERATE 50/100 | HIGH 55/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.3558 | 44.683 | 31.190 | +1.86% | -0.30% | 2.74x | 28.9 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | XMR/USD | 400.77 | 43.526 | 44.758 | +0.29% | -0.06% | 0.91x | 24.5 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00883 | 40.294 | 26.503 | +0.57% | +0.46% | 2.15x | 22.7 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.2291 | 38.437 | 23.660 | +1.37% | +3.52% | 0.72x | 35.3 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | WEAK 34/100 | EXTREME 97/100 | Do nothing | WATCH |
| 6 | ADA/USD | 0.123968 | 37.492 | 40.595 | +0.30% | -0.15% | 0.76x | 7.5 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.3583 | 35.840 | 36.797 | +1.06% | +0.53% | 0.64x | 5.2 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | FIGHT/USD | 0.01943 | 18.821 | 21.679 | +0.73% | -0.05% | 0.74x | 31.1 | 2026-12-28T01:31:00.218960+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 47.794 | 0.03938 | +0.05% | 1.29x |
| 2 | XMR/USD | 44.758 | 400.77 | -0.06% | 0.91x |
| 3 | ADA/USD | 40.595 | 0.123968 | -0.15% | 0.76x |
| 4 | PEARL/USD | 36.797 | 1.3583 | +0.53% | 0.64x |
| 5 | RIVER/USD | 31.190 | 1.3558 | -0.30% | 2.74x |
| 6 | MON/USD | 26.503 | 0.00883 | +0.46% | 2.15x |
| 7 | ICNT/USD | 23.660 | 0.2291 | +3.52% | 0.72x |
| 8 | FIGHT/USD | 21.679 | 0.01943 | -0.05% | 0.74x |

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

- Persisted scans: 5624; predictions: 54280; observations: 3396191.
- Matured sampled outcomes across 1/6/24/48h: 164972; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52202007793 · **Generation:** 5624 · **Legacy run:** 52202007793
**Main quote time:** 2026-12-28T01:31:04.515176+00:00 · **Legacy report time:** 2026-12-28T01:31:27.980531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03938 | 50.92 | +0.05% | 1.29x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 2 | RIVER/USD | 1.3558 | 44.68 | -0.30% | 2.74x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 3 | XMR/USD | 400.77 | 43.53 | -0.06% | 0.91x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | MON/USD ⭐ | 0.00883 | 40.29 | +0.46% | 2.15x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 5 | ICNT/USD | 0.2291 | 38.44 | +3.52% | 0.72x | WEAK 34/100 | EXTREME 97/100 | Do nothing |
| 6 | ADA/USD | 0.123968 | 37.49 | -0.15% | 0.76x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 7 | PEARL/USD | 1.3583 | 35.84 | +0.53% | 0.64x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 8 | FIGHT/USD | 0.01943 | 18.82 | -0.05% | 0.74x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03933 | 47.09 | +0.05% | 1.29x | 29654 | MODERATE 59/100 | HIGH 55/100 | Watch |
| 2 | MON/USD ⭐ | 0.00883 | 37.13 | +0.46% | 2.15x | 3012 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** NIGHT/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
