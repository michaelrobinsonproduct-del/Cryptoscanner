# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T07:03:16.780033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47768194285
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 06219ec0ae8501fb8b51ab060ac9d4fec959d56c (atomic ledger/results publication)
**Ledger generation:** 3356 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.653e-06 | 94.486 | 82.358 | +4.10% | -0.11% | 2.27x | 2.7 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1493.74 | 88.326 | 85.810 | +4.41% | -0.35% | 1.43x | 0.1 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 48224.9 | 87.017 | 82.743 | +3.96% | -0.33% | 1.59x | 0.0 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79443 | 85.158 | 77.834 | +3.28% | -0.40% | 1.93x | 0.3 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 25.063 | 82.679 | 89.026 | +6.81% | -0.30% | 0.52x | 8.0 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 61.99 | 76.552 | 63.809 | +1.37% | -0.45% | 7.15x | 1.6 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 307.34 | 75.065 | 71.990 | +3.05% | +0.09% | 1.26x | 8.8 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SHX/USD | 0.003147 | 70.986 | 63.989 | +4.90% | +0.00% | 1.70x | 3.2 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XDG/USD | 0.050171 | 69.639 | 71.405 | +2.39% | -0.52% | 1.08x | 0.7 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04656 | 62.021 | 62.351 | +2.60% | +0.11% | 0.91x | 2.1 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BCH/USD | 186.67 | 58.781 | 64.905 | +3.48% | -0.48% | 0.63x | 6.9 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.66589 | 57.848 | 64.367 | +1.60% | -0.69% | 0.69x | 3.7 | 2026-12-07T07:03:08.304021+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.026 | 25.063 | -0.30% | 0.52x |
| 2 | ETH/USD | 85.810 | 1493.74 | -0.35% | 1.43x |
| 3 | XBT/USD | 82.743 | 48224.9 | -0.33% | 1.59x |
| 4 | PEPE/USD | 82.358 | 3.653e-06 | -0.11% | 2.27x |
| 5 | XRP/USD | 77.834 | 0.79443 | -0.40% | 1.93x |
| 6 | XMR/USD | 71.990 | 307.34 | +0.09% | 1.26x |
| 7 | XDG/USD | 71.405 | 0.050171 | -0.52% | 1.08x |
| 8 | BCH/USD | 64.905 | 186.67 | -0.48% | 0.63x |
| 9 | LINK/USD | 64.367 | 7.66589 | -0.69% | 0.69x |
| 10 | SHX/USD | 63.989 | 0.003147 | +0.00% | 1.70x |
| 11 | SOL/USD | 63.809 | 61.99 | -0.45% | 7.15x |
| 12 | NIGHT/USD | 62.351 | 0.04656 | +0.11% | 0.91x |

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

- Persisted scans: 3356; predictions: 31196; observations: 2035512.
- Matured sampled outcomes across 1/6/24/48h: 88273; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47768194285 · **Generation:** 3356 · **Legacy run:** 47768194285
**Main quote time:** 2026-12-07T07:03:16.780033+00:00 · **Legacy report time:** 2026-12-07T07:03:58.735109+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.653e-06 | 94.49 | -0.11% | 2.27x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1493.74 | 88.33 | -0.35% | 1.43x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 48224.9 | 87.02 | -0.33% | 1.59x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.79443 | 85.16 | -0.40% | 1.93x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 25.063 | 82.68 | -0.30% | 0.52x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 61.99 | 76.55 | -0.45% | 7.15x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD ⭐ | 307.34 | 75.07 | +0.09% | 1.26x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | SHX/USD | 0.003147 | 70.99 | +0.00% | 1.70x | STRONG 70/100 | HIGH 67/100 | Watch |
| 9 | XDG/USD | 0.050171 | 69.64 | -0.52% | 1.08x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 10 | NIGHT/USD | 0.04656 | 62.02 | +0.11% | 0.91x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | BCH/USD | 186.67 | 58.78 | -0.48% | 0.63x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.66589 | 57.85 | -0.69% | 0.69x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 307.49 | 75.58 | +0.09% | 1.26x | 13781 | MODERATE 68/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
