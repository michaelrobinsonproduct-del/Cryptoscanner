# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T06:28:47.562980+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46233345108
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8bfa10c65a6f098711fdeff313da4c1479a7e38d (atomic ledger/results publication)
**Ledger generation:** 2264 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05558 | 84.741 | 91.115 | +5.54% | +0.07% | 0.33x | 5.4 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | LINK/USD | 9.23039 | 69.199 | 56.493 | +2.11% | -0.46% | 2.72x | 3.3 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 726.45 | 61.004 | 60.926 | +1.00% | -0.42% | 1.22x | 2.2 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.14 | 52.704 | 58.895 | +0.67% | -0.06% | 0.41x | 1.6 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SOL/USD | 70.87 | 52.085 | 58.168 | +0.55% | -0.08% | 0.43x | 1.4 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1650.84 | 50.636 | 57.002 | +0.29% | +0.06% | 0.33x | 0.1 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.300714 | 33.640 | 38.379 | +0.41% | +0.10% | 0.48x | 0.0 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002576 | 33.376 | 38.227 | +1.46% | -0.19% | 0.61x | 7.8 | 2026-11-29T06:28:39.952391+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.115 | 0.05558 | +0.07% | 0.33x |
| 2 | ZEC/USD | 60.926 | 726.45 | -0.42% | 1.22x |
| 3 | HYPE/USD | 58.895 | 63.14 | -0.06% | 0.41x |
| 4 | SOL/USD | 58.168 | 70.87 | -0.08% | 0.43x |
| 5 | ETH/USD | 57.002 | 1650.84 | +0.06% | 0.33x |
| 6 | LINK/USD | 56.493 | 9.23039 | -0.46% | 2.72x |
| 7 | TRX/USD | 38.379 | 0.300714 | +0.10% | 0.48x |
| 8 | PUMP/USD | 38.227 | 0.002576 | -0.19% | 0.61x |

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

- Persisted scans: 2264; predictions: 19872; observations: 1371190.
- Matured sampled outcomes across 1/6/24/48h: 49643; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46233345108 · **Generation:** 2264 · **Legacy run:** 46233345108
**Main quote time:** 2026-11-29T06:28:47.562980+00:00 · **Legacy report time:** 2026-11-29T06:29:36.233072+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05558 | 84.74 | +0.07% | 0.33x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 2 | LINK/USD | 9.23039 | 69.20 | -0.46% | 2.72x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 726.45 | 61.00 | -0.42% | 1.22x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | HYPE/USD | 63.14 | 52.70 | -0.06% | 0.41x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SOL/USD | 70.87 | 52.09 | -0.08% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ETH/USD | 1650.84 | 50.64 | +0.06% | 0.33x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.300714 | 33.64 | +0.10% | 0.48x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 8 | PUMP/USD | 0.002576 | 33.38 | -0.19% | 0.61x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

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
