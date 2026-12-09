# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T11:43:57.779001+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48293609640
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b1720b0da7b84f78f61f461b2ef46d4271d4215 (atomic ledger/results publication)
**Ledger generation:** 3539 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48550.4 | 74.173 | 73.589 | +2.66% | +0.42% | 0.85x | 0.0 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.3273 | 73.515 | 75.169 | +8.59% | -0.27% | 0.97x | 9.2 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.32 | 68.451 | 76.970 | +3.37% | -0.18% | 0.24x | 3.3 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0487349 | 67.644 | 52.138 | +0.43% | +0.10% | 11.14x | 3.9 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 60.79 | 67.576 | 66.374 | +1.86% | +0.53% | 0.86x | 3.3 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LTC/USD | 35.55 | 66.209 | 65.814 | +1.75% | +0.23% | 0.93x | 2.8 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.08567 | 60.221 | 71.352 | +8.14% | -1.17% | 0.47x | 20.1 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | WEAK 25/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04452 | 58.812 | 45.138 | +0.27% | +0.25% | 2.24x | 2.2 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1444.76 | 58.805 | 62.993 | +1.15% | +0.15% | 0.51x | 0.1 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79671 | 56.749 | 61.840 | +1.04% | +0.15% | 0.41x | 0.9 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.699 | 54.038 | 37.546 | +0.41% | +0.30% | 2.82x | 3.5 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ADA/USD | 0.128603 | 49.880 | 56.119 | +0.85% | +0.18% | 0.28x | 3.9 | 2026-12-09T11:43:50.124421+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 76.970 | 61.32 | -0.18% | 0.24x |
| 2 | ANTS/USD | 75.169 | 0.3273 | -0.27% | 0.97x |
| 3 | XBT/USD | 73.589 | 48550.4 | +0.42% | 0.85x |
| 4 | USELESS/USD | 71.352 | 0.08567 | -1.17% | 0.47x |
| 5 | SOL/USD | 66.374 | 60.79 | +0.53% | 0.86x |
| 6 | LTC/USD | 65.814 | 35.55 | +0.23% | 0.93x |
| 7 | ETH/USD | 62.993 | 1444.76 | +0.15% | 0.51x |
| 8 | XRP/USD | 61.840 | 0.79671 | +0.15% | 0.41x |
| 9 | ADA/USD | 56.119 | 0.128603 | +0.18% | 0.28x |
| 10 | XDG/USD | 52.138 | 0.0487349 | +0.10% | 11.14x |
| 11 | NIGHT/USD | 45.138 | 0.04452 | +0.25% | 2.24x |
| 12 | AVAX/USD | 37.546 | 5.699 | +0.30% | 2.82x |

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

- Persisted scans: 3539; predictions: 33196; observations: 2144923.
- Matured sampled outcomes across 1/6/24/48h: 93466; gap abstentions: 35941. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48293609640 · **Generation:** 3539 · **Legacy run:** 48293609640
**Main quote time:** 2026-12-09T11:43:57.779001+00:00 · **Legacy report time:** 2026-12-09T11:44:26.385831+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48550.4 | 74.17 | +0.42% | 0.85x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | ANTS/USD | 0.3273 | 73.52 | -0.27% | 0.97x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 3 | HYPE/USD | 61.32 | 68.45 | -0.18% | 0.24x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | XDG/USD | 0.0487349 | 67.64 | +0.10% | 11.14x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 60.79 | 67.58 | +0.53% | 0.86x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD | 35.55 | 66.21 | +0.23% | 0.93x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | USELESS/USD | 0.08567 | 60.22 | -1.17% | 0.47x | WEAK 25/100 | EXTREME 97/100 | Do nothing |
| 8 | NIGHT/USD | 0.04452 | 58.81 | +0.25% | 2.24x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1444.76 | 58.81 | +0.15% | 0.51x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.79671 | 56.75 | +0.15% | 0.41x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.699 | 54.04 | +0.30% | 2.82x | STRONG 82/100 | HIGH 60/100 | Watch |
| 12 | ADA/USD | 0.128603 | 49.88 | +0.18% | 0.28x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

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
