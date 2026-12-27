# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T21:30:11.705963+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52173091889
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** abaa3ef4dfa425c8fd85f2a3c5bf96f7c0fe6dca (atomic ledger/results publication)
**Ledger generation:** 5608 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 402.92 | 78.410 | 74.373 | +3.55% | -0.32% | 1.57x | 10.9 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003391 | 77.327 | 78.476 | +8.37% | -0.26% | 1.02x | 8.8 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03934 | 75.710 | 61.598 | +2.61% | -0.18% | 3.18x | 2.5 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.7235 | 71.499 | 70.122 | +4.99% | -0.06% | 1.17x | 16.2 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SOL/USD | 60.43 | 64.569 | 60.130 | +0.85% | -0.10% | 1.49x | 1.7 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1587.55 | 59.593 | 58.679 | +0.60% | -0.14% | 1.16x | 1.0 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 49673.5 | 57.376 | 60.320 | +0.76% | -0.26% | 0.84x | 0.0 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.5923 | 56.633 | 47.500 | +1.06% | -0.33% | 2.08x | 4.6 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.94 | 53.703 | 56.848 | +0.65% | -0.19% | 0.78x | 1.4 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286445 | 33.200 | 35.880 | +0.26% | +0.01% | 0.73x | 0.0 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | CC/USD | 0.09066 | 24.159 | 34.767 | +0.42% | -0.36% | 0.12x | 5.5 | 2026-12-27T21:30:04.153580+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.476 | 0.003391 | -0.26% | 1.02x |
| 2 | XMR/USD | 74.373 | 402.92 | -0.32% | 1.57x |
| 3 | DGAI/USD | 70.122 | 0.7235 | -0.06% | 1.17x |
| 4 | NIGHT/USD | 61.598 | 0.03934 | -0.18% | 3.18x |
| 5 | XBT/USD | 60.320 | 49673.5 | -0.26% | 0.84x |
| 6 | SOL/USD | 60.130 | 60.43 | -0.10% | 1.49x |
| 7 | ETH/USD | 58.679 | 1587.55 | -0.14% | 1.16x |
| 8 | HYPE/USD | 56.848 | 69.94 | -0.19% | 0.78x |
| 9 | UNI/USD | 47.500 | 4.5923 | -0.33% | 2.08x |
| 10 | TRX/USD | 35.880 | 0.286445 | +0.01% | 0.73x |
| 11 | CC/USD | 34.767 | 0.09066 | -0.36% | 0.12x |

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

- Persisted scans: 5608; predictions: 54166; observations: 3386527.
- Matured sampled outcomes across 1/6/24/48h: 164355; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52173091889 · **Generation:** 5608 · **Legacy run:** 52173091889
**Main quote time:** 2026-12-27T21:30:11.705963+00:00 · **Legacy report time:** 2026-12-27T21:30:45.054680+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 402.92 | 78.41 | -0.32% | 1.57x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 2 | PUMP/USD | 0.003391 | 77.33 | -0.26% | 1.02x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | NIGHT/USD | 0.03934 | 75.71 | -0.18% | 3.18x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD | 0.7235 | 71.50 | -0.06% | 1.17x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | SOL/USD | 60.43 | 64.57 | -0.10% | 1.49x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1587.55 | 59.59 | -0.14% | 1.16x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 49673.5 | 57.38 | -0.26% | 0.84x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | UNI/USD | 4.5923 | 56.63 | -0.33% | 2.08x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 69.94 | 53.70 | -0.19% | 0.78x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | TRX/USD | 0.286445 | 33.20 | +0.01% | 0.73x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 11 | CC/USD | 0.09066 | 24.16 | -0.36% | 0.12x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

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
