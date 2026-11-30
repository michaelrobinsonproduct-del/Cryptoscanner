# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:51:29.362491+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46510207411
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0bb4f6e9b1530564225436dce539b14da71136eb (atomic ledger/results publication)
**Ledger generation:** 2492 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 776.14 | 81.408 | 76.801 | +3.43% | +1.22% | 0.85x | 4.4 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9646 | 74.176 | 55.463 | +0.36% | +0.74% | 5.73x | 4.0 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0578977 | 67.378 | 59.090 | +0.80% | +0.43% | 1.61x | 1.5 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 6.406 | 63.098 | 44.875 | +0.31% | +0.64% | 9.70x | 4.7 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DOT/USD | 0.6406 | 59.998 | 42.801 | +1.57% | +0.44% | 4.60x | 3.1 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.737 | 54.976 | 56.548 | +3.95% | -0.09% | 0.89x | 13.5 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | AAVE/USD | 93.13 | 53.905 | 43.680 | +1.66% | +0.78% | 1.63x | 8.6 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6629 | 50.842 | 35.980 | +0.31% | +1.15% | 1.91x | 4.7 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0996 | 50.693 | 33.165 | +0.30% | +0.51% | 3.18x | 10.0 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.48e-06 | 39.225 | 40.597 | +0.26% | +0.38% | 0.68x | 5.7 | 2026-11-30T20:51:20.696810+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.801 | 776.14 | +1.22% | 0.85x |
| 2 | XDG/USD | 59.090 | 0.0578977 | +0.43% | 1.61x |
| 3 | TRUMP/USD | 56.548 | 0.737 | -0.09% | 0.89x |
| 4 | NEAR/USD | 55.463 | 2.9646 | +0.74% | 5.73x |
| 5 | AVAX/USD | 44.875 | 6.406 | +0.64% | 9.70x |
| 6 | AAVE/USD | 43.680 | 93.13 | +0.78% | 1.63x |
| 7 | DOT/USD | 42.801 | 0.6406 | +0.44% | 4.60x |
| 8 | PEPE/USD | 40.597 | 3.48e-06 | +0.38% | 0.68x |
| 9 | UNI/USD | 35.980 | 4.6629 | +1.15% | 1.91x |
| 10 | ENA/USD | 33.165 | 0.0996 | +0.51% | 3.18x |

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

- Persisted scans: 2492; predictions: 22216; observations: 1510068.
- Matured sampled outcomes across 1/6/24/48h: 57925; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46510207411 · **Generation:** 2492 · **Legacy run:** 46510207411
**Main quote time:** 2026-11-30T20:51:29.362491+00:00 · **Legacy report time:** 2026-11-30T20:52:19.177828+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 776.14 | 81.41 | +1.22% | 0.85x | STRONG 71/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.9646 | 74.18 | +0.74% | 5.73x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0578977 | 67.38 | +0.43% | 1.61x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | AVAX/USD | 6.406 | 63.10 | +0.64% | 9.70x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | DOT/USD ⭐ | 0.6406 | 60.00 | +0.44% | 4.60x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 6 | TRUMP/USD | 0.737 | 54.98 | -0.09% | 0.89x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | AAVE/USD | 93.13 | 53.91 | +0.78% | 1.63x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | UNI/USD | 4.6629 | 50.84 | +1.15% | 1.91x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | ENA/USD | 0.0996 | 50.69 | +0.51% | 3.18x | STRONG 75/100 | HIGH 66/100 | Watch |
| 10 | PEPE/USD | 3.48e-06 | 39.22 | +0.38% | 0.68x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.641 | 61.71 | +0.44% | 4.60x | 9116 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.057926 | 57.58 | +0.43% | 1.61x | 7236 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
