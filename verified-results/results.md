# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T14:01:05.000917+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51599066739
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 598449d842f98af2d6764848e978fbe930c7a062 (atomic ledger/results publication)
**Ledger generation:** 5279 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002984 | 101.442 | 84.425 | +6.88% | +0.40% | 3.18x | 10.1 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 756.92 | 95.195 | 98.520 | +6.35% | -0.03% | 0.68x | 1.9 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | VVV/USD | 33.906 | 94.770 | 83.697 | +4.65% | -0.79% | 3.01x | 7.7 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48512.3 | 91.519 | 77.443 | +3.21% | -0.18% | 2.53x | 0.0 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1326 | 81.354 | 80.748 | +5.24% | -0.08% | 1.10x | 15.1 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.05 | 77.141 | 63.728 | +1.35% | -0.32% | 2.60x | 1.4 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.42 | 74.178 | 69.081 | +2.13% | -0.38% | 1.70x | 1.7 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.130446 | 73.987 | 59.420 | +2.36% | -0.09% | 2.78x | 1.4 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1565 | 73.650 | 72.933 | +2.65% | -0.22% | 1.18x | 1.3 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79261 | 71.283 | 71.265 | +2.37% | +0.05% | 0.97x | 0.6 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | STRK/USD | 0.05976 | 65.969 | 77.036 | +8.58% | -0.65% | 0.22x | 16.8 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | INJ/USD | 5.267 | 62.927 | 70.087 | +5.42% | -0.30% | 0.44x | 5.7 | 2026-12-24T14:00:58.264224+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.520 | 756.92 | -0.03% | 0.68x |
| 2 | PUMP/USD | 84.425 | 0.002984 | +0.40% | 3.18x |
| 3 | VVV/USD | 83.697 | 33.906 | -0.79% | 3.01x |
| 4 | ENA/USD | 80.748 | 0.1326 | -0.08% | 1.10x |
| 5 | XBT/USD | 77.443 | 48512.3 | -0.18% | 2.53x |
| 6 | STRK/USD | 77.036 | 0.05976 | -0.65% | 0.22x |
| 7 | ETH/USD | 72.933 | 1565 | -0.22% | 1.18x |
| 8 | XRP/USD | 71.265 | 0.79261 | +0.05% | 0.97x |
| 9 | INJ/USD | 70.087 | 5.267 | -0.30% | 0.44x |
| 10 | SOL/USD | 69.081 | 60.42 | -0.38% | 1.70x |
| 11 | HYPE/USD | 63.728 | 69.05 | -0.32% | 2.60x |
| 12 | ADA/USD | 59.420 | 0.130446 | -0.09% | 2.78x |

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

- Persisted scans: 5279; predictions: 51090; observations: 3188050.
- Matured sampled outcomes across 1/6/24/48h: 151119; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1115 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51599066739 · **Generation:** 5279 · **Legacy run:** 51599066739
**Main quote time:** 2026-12-24T14:01:05.000917+00:00 · **Legacy report time:** 2026-12-24T14:02:03.314636+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002984 | 101.44 | +0.40% | 3.18x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 756.92 | 95.20 | -0.03% | 0.68x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | VVV/USD | 33.906 | 94.77 | -0.79% | 3.01x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 48512.3 | 91.52 | -0.18% | 2.53x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.1326 | 81.35 | -0.08% | 1.10x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 6 | HYPE/USD | 69.05 | 77.14 | -0.32% | 2.60x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.42 | 74.18 | -0.38% | 1.70x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.130446 | 73.99 | -0.09% | 2.78x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1565 | 73.65 | -0.22% | 1.18x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.79261 | 71.28 | +0.05% | 0.97x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | STRK/USD | 0.05976 | 65.97 | -0.65% | 0.22x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | INJ/USD | 5.267 | 62.93 | -0.30% | 0.44x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002984 | 89.44 | +0.40% | 3.18x | 6968 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
