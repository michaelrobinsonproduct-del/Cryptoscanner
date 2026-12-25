# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T15:41:57.818153+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51807930732
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ac03ba00a0faccc65448eb8d3e7b12d9340d82b (atomic ledger/results publication)
**Ledger generation:** 5390 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70865 | 80.149 | 80.564 | +7.66% | -0.05% | 0.98x | 16.0 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.5505 | 75.309 | 78.429 | +10.83% | -3.62% | 4.55x | 3.6 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.03761 | 63.235 | 62.262 | +3.58% | -0.53% | 1.36x | 2.7 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.099698 | 62.261 | 56.414 | +4.02% | -1.83% | 5.07x | 15.0 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1567.45 | 59.324 | 58.126 | +0.45% | -0.08% | 1.16x | 0.1 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DOT/USD | 0.561 | 49.573 | 37.495 | +0.36% | -0.58% | 4.56x | 3.6 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08404 | 48.221 | 51.294 | +1.87% | +0.00% | 0.69x | 1.2 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | FIL/USD | 0.4469 | 47.436 | 33.774 | +0.88% | -0.27% | 5.88x | 9.0 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 9 | CRV/USD | 0.13816 | 42.098 | 45.458 | +2.73% | -0.19% | 0.76x | 13.0 | 2026-12-25T15:41:49.416676+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 80.564 | 0.70865 | -0.05% | 0.98x |
| 2 | ANTS/USD | 78.429 | 0.5505 | -3.62% | 4.55x |
| 3 | NIGHT/USD | 62.262 | 0.03761 | -0.53% | 1.36x |
| 4 | ETH/USD | 58.126 | 1567.45 | -0.08% | 1.16x |
| 5 | CAP/USD | 56.414 | 0.099698 | -1.83% | 5.07x |
| 6 | CC/USD | 51.294 | 0.08404 | +0.00% | 0.69x |
| 7 | CRV/USD | 45.458 | 0.13816 | -0.19% | 0.76x |
| 8 | DOT/USD | 37.495 | 0.561 | -0.58% | 4.56x |
| 9 | FIL/USD | 33.774 | 0.4469 | -0.27% | 5.88x |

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

- Persisted scans: 5390; predictions: 52367; observations: 3254980.
- Matured sampled outcomes across 1/6/24/48h: 156001; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51807930732 · **Generation:** 5390 · **Legacy run:** 51807930732
**Main quote time:** 2026-12-25T15:41:57.818153+00:00 · **Legacy report time:** 2026-12-25T15:42:21.556581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70865 | 80.15 | -0.05% | 0.98x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 2 | ANTS/USD | 0.5505 | 75.31 | -3.62% | 4.55x | MODERATE 68/100 | VERY_HIGH 70/100 | Do nothing |
| 3 | NIGHT/USD | 0.03761 | 63.24 | -0.53% | 1.36x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD | 0.099698 | 62.26 | -1.83% | 5.07x | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ETH/USD | 1567.45 | 59.32 | -0.08% | 1.16x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | DOT/USD | 0.561 | 49.57 | -0.58% | 4.56x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08404 | 48.22 | +0.00% | 0.69x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | FIL/USD | 0.4469 | 47.44 | -0.27% | 5.88x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 9 | CRV/USD | 0.13816 | 42.10 | -0.19% | 0.76x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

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
