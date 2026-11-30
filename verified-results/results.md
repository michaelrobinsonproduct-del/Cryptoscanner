# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:39:01.459729+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46347918559
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c3f122b3f8a2560dbf53f6d812e15328e163a27e (atomic ledger/results publication)
**Ledger generation:** 2392 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 768.68 | 74.392 | 70.016 | +2.43% | +0.08% | 1.40x | 4.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1666.54 | 73.525 | 60.047 | +0.73% | -0.30% | 4.89x | 0.1 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9777 | 70.673 | 58.577 | +0.80% | -0.47% | 2.45x | 4.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0576509 | 68.636 | 55.977 | +0.37% | -0.47% | 2.79x | 0.2 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 9.17022 | 66.104 | 53.438 | +0.26% | -0.47% | 5.18x | 0.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.74 | 65.309 | 62.640 | +1.31% | -0.80% | 1.67x | 3.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.05451 | 63.526 | 63.350 | +5.11% | -0.37% | 1.20x | 7.3 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | XBT/USD | 60270.8 | 56.984 | 58.691 | +0.53% | -0.19% | 0.92x | 0.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SOL/USD | 71.75 | 53.947 | 58.523 | +0.60% | -0.37% | 0.73x | 1.4 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 557.56 | 52.595 | 38.087 | +0.57% | -0.10% | 5.28x | 1.8 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XRP/USD | 0.9433 | 49.213 | 58.136 | +0.59% | -0.16% | 0.19x | 2.0 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.144499 | 46.285 | 48.483 | +0.26% | -0.70% | 1.13x | 3.2 | 2026-11-30T03:38:55.285265+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.016 | 768.68 | +0.08% | 1.40x |
| 2 | ZAMA/USD | 63.350 | 0.05451 | -0.37% | 1.20x |
| 3 | HYPE/USD | 62.640 | 66.74 | -0.80% | 1.67x |
| 4 | ETH/USD | 60.047 | 1666.54 | -0.30% | 4.89x |
| 5 | XBT/USD | 58.691 | 60270.8 | -0.19% | 0.92x |
| 6 | NEAR/USD | 58.577 | 2.9777 | -0.47% | 2.45x |
| 7 | SOL/USD | 58.523 | 71.75 | -0.37% | 0.73x |
| 8 | XRP/USD | 58.136 | 0.9433 | -0.16% | 0.19x |
| 9 | XDG/USD | 55.977 | 0.0576509 | -0.47% | 2.79x |
| 10 | LINK/USD | 53.438 | 9.17022 | -0.47% | 5.18x |
| 11 | ADA/USD | 48.483 | 0.144499 | -0.70% | 1.13x |
| 12 | BNB/USD | 38.087 | 557.56 | -0.10% | 5.28x |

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

- Persisted scans: 2392; predictions: 21053; observations: 1449142.
- Matured sampled outcomes across 1/6/24/48h: 54078; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46347918559 · **Generation:** 2392 · **Legacy run:** 46347918559
**Main quote time:** 2026-11-30T03:39:01.459729+00:00 · **Legacy report time:** 2026-11-30T03:39:53.165978+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 768.68 | 74.39 | +0.08% | 1.40x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1666.54 | 73.53 | -0.30% | 4.89x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.9777 | 70.67 | -0.47% | 2.45x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0576509 | 68.64 | -0.47% | 2.79x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 9.17022 | 66.10 | -0.47% | 5.18x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 66.74 | 65.31 | -0.80% | 1.67x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | ZAMA/USD | 0.05451 | 63.53 | -0.37% | 1.20x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 8 | XBT/USD | 60270.8 | 56.98 | -0.19% | 0.92x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | SOL/USD | 71.75 | 53.95 | -0.37% | 0.73x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 557.56 | 52.59 | -0.10% | 5.28x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | XRP/USD | 0.9433 | 49.21 | -0.16% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.144499 | 46.28 | -0.70% | 1.13x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 769.37 | 77.12 | +0.08% | 1.40x | 26329 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
