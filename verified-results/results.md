# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T07:39:39.633192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46374773288
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 87202e1dca004fdac260181abb24a76b77055103 (atomic ledger/results publication)
**Ledger generation:** 2415 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.52 | 72.544 | 60.296 | +0.97% | -0.55% | 10.74x | 3.0 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9758 | 65.674 | 57.788 | +0.73% | -0.39% | 1.99x | 4.7 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XCN/USD | 0.00314 | 57.401 | 65.467 | +6.80% | -0.32% | 0.35x | 31.8 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 757.28 | 55.010 | 59.483 | +0.91% | -0.22% | 0.66x | 3.8 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PEPE/USD | 3.526e-06 | 53.654 | 54.401 | +1.58% | -0.20% | 1.02x | 2.8 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XMR/USD | 408.79 | 49.079 | 52.149 | +0.26% | +0.22% | 0.58x | 9.3 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1658.87 | 48.362 | 56.802 | +0.26% | -0.28% | 0.29x | 0.1 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0576188 | 46.846 | 56.057 | +0.32% | -0.21% | 0.18x | 0.6 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | WLD/USD | 0.2427 | 41.121 | 34.978 | +0.58% | +0.00% | 1.61x | 4.1 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |
| 10 | POL/USD | 0.07574 | 38.044 | 31.345 | +0.33% | -0.05% | 1.70x | 5.3 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 11 | BAT/USD | 0.07429 | 34.407 | 37.614 | +1.03% | -0.09% | 0.73x | 1.3 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.6344 | 28.476 | 36.007 | +0.59% | -0.08% | 0.29x | 1.6 | 2026-11-30T07:39:31.566076+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XCN/USD | 65.467 | 0.00314 | -0.32% | 0.35x |
| 2 | HYPE/USD | 60.296 | 66.52 | -0.55% | 10.74x |
| 3 | ZEC/USD | 59.483 | 757.28 | -0.22% | 0.66x |
| 4 | NEAR/USD | 57.788 | 2.9758 | -0.39% | 1.99x |
| 5 | ETH/USD | 56.802 | 1658.87 | -0.28% | 0.29x |
| 6 | XDG/USD | 56.057 | 0.0576188 | -0.21% | 0.18x |
| 7 | PEPE/USD | 54.401 | 3.526e-06 | -0.20% | 1.02x |
| 8 | XMR/USD | 52.149 | 408.79 | +0.22% | 0.58x |
| 9 | BAT/USD | 37.614 | 0.07429 | -0.09% | 0.73x |
| 10 | DOT/USD | 36.007 | 0.6344 | -0.08% | 0.29x |
| 11 | WLD/USD | 34.978 | 0.2427 | +0.00% | 1.61x |
| 12 | POL/USD | 31.345 | 0.07574 | -0.05% | 1.70x |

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

- Persisted scans: 2415; predictions: 21327; observations: 1463147.
- Matured sampled outcomes across 1/6/24/48h: 54973; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 182 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46374773288 · **Generation:** 2415 · **Legacy run:** 46374773288
**Main quote time:** 2026-11-30T07:39:39.633192+00:00 · **Legacy report time:** 2026-11-30T07:40:44.847515+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.52 | 72.54 | -0.55% | 10.74x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.9758 | 65.67 | -0.39% | 1.99x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | XCN/USD | 0.00314 | 57.40 | -0.32% | 0.35x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 4 | ZEC/USD | 757.28 | 55.01 | -0.22% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PEPE/USD | 3.526e-06 | 53.65 | -0.20% | 1.02x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | XMR/USD | 408.79 | 49.08 | +0.22% | 0.58x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1658.87 | 48.36 | -0.28% | 0.29x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0576188 | 46.85 | -0.21% | 0.18x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | WLD/USD | 0.2427 | 41.12 | +0.00% | 1.61x | MODERATE 56/100 | HIGH 60/100 | Watch |
| 10 | POL/USD | 0.07574 | 38.04 | -0.05% | 1.70x | WEAK 39/100 | HIGH 66/100 | Watch |
| 11 | BAT/USD | 0.07429 | 34.41 | -0.09% | 0.73x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 12 | DOT/USD | 0.6344 | 28.48 | -0.08% | 0.29x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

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
