# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T18:15:54.283796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47170592678
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 54867f66e4f6eb9abb02e0ae0cca614f4e0e9cd3 (atomic ledger/results publication)
**Ledger generation:** 2893 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3459 | 91.292 | 98.207 | +6.51% | -1.53% | 1.08x | 3.6 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 2 | NIGHT/USD | 0.0496 | 69.885 | 80.417 | +4.03% | -1.12% | 0.50x | 2.0 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8154 | 63.890 | 73.427 | +5.13% | -2.09% | 1.09x | 6.1 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | PAXG/USD | 3723.19 | 63.149 | 72.453 | +2.59% | -0.29% | 0.21x | 1.3 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.59886 | 62.811 | 52.265 | +3.56% | -0.89% | 6.35x | 17.2 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XAUT/USD | 3722.4 | 54.396 | 59.928 | +2.49% | -0.21% | 0.55x | 0.3 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | INJ/USD | 6.125 | 51.492 | 62.245 | +1.68% | -0.95% | 0.40x | 6.5 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BAT/USD | 0.0717 | 37.985 | 38.025 | +1.23% | -1.33% | 1.66x | 5.6 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04594 | 25.293 | 37.887 | +1.08% | -2.04% | 0.76x | 6.5 | 2026-12-03T18:15:49.603306+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 98.207 | 3.3459 | -1.53% | 1.08x |
| 2 | NIGHT/USD | 80.417 | 0.0496 | -1.12% | 0.50x |
| 3 | TRUMP/USD | 73.427 | 0.8154 | -2.09% | 1.09x |
| 4 | PAXG/USD | 72.453 | 3723.19 | -0.29% | 0.21x |
| 5 | INJ/USD | 62.245 | 6.125 | -0.95% | 0.40x |
| 6 | XAUT/USD | 59.928 | 3722.4 | -0.21% | 0.55x |
| 7 | MORPHO/USD | 52.265 | 1.59886 | -0.89% | 6.35x |
| 8 | BAT/USD | 38.025 | 0.0717 | -1.33% | 1.66x |
| 9 | XPL/USD | 37.887 | 0.04594 | -2.04% | 0.76x |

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

- Persisted scans: 2893; predictions: 26416; observations: 1754798.
- Matured sampled outcomes across 1/6/24/48h: 73103; gap abstentions: 27951. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47170592678 · **Generation:** 2893 · **Legacy run:** 47170592678
**Main quote time:** 2026-12-03T18:15:54.283796+00:00 · **Legacy report time:** 2026-12-03T18:16:38.973996+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3459 | 91.29 | -1.53% | 1.08x | MODERATE 56/100 | VERY_HIGH 72/100 | Do nothing |
| 2 | NIGHT/USD | 0.0496 | 69.88 | -1.12% | 0.50x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 3 | TRUMP/USD | 0.8154 | 63.89 | -2.09% | 1.09x | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | PAXG/USD | 3723.19 | 63.15 | -0.29% | 0.21x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | MORPHO/USD | 1.59886 | 62.81 | -0.89% | 6.35x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 6 | XAUT/USD | 3722.4 | 54.40 | -0.21% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | INJ/USD | 6.125 | 51.49 | -0.95% | 0.40x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BAT/USD | 0.0717 | 37.98 | -1.33% | 1.66x | WEAK 39/100 | VERY_HIGH 70/100 | Do nothing |
| 9 | XPL/USD | 0.04594 | 25.29 | -2.04% | 0.76x | WEAK 18/100 | VERY_HIGH 77/100 | Do nothing |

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
