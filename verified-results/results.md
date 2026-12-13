# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T16:46:38.351668+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49135439167
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1f393b3295da45ece9d4fcc6e215ece39b8e0c4 (atomic ledger/results publication)
**Ledger generation:** 4023 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.92 | 86.545 | 73.424 | +2.75% | -0.38% | 2.94x | 1.6 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9352 | 77.795 | 65.474 | +3.93% | -0.54% | 9.14x | 5.1 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 23.067 | 75.513 | 62.566 | +3.59% | -0.07% | 2.33x | 4.8 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.09 | 74.412 | 62.975 | +4.97% | -0.71% | 3.36x | 9.6 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78153 | 73.080 | 58.278 | +0.56% | -0.04% | 7.27x | 1.3 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 57.36 | 71.656 | 57.439 | +0.47% | -0.16% | 2.66x | 1.7 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1466.44 | 70.993 | 58.300 | +0.61% | -0.46% | 2.60x | 2.0 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ZEC/USD | 720.02 | 62.828 | 58.411 | +0.84% | -0.39% | 1.64x | 5.0 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.85285 | 61.649 | 61.463 | +3.25% | -0.10% | 1.07x | 11.7 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5006 | 61.299 | 59.955 | +1.11% | -0.18% | 1.23x | 5.6 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276067 | 56.206 | 42.679 | +1.22% | -0.12% | 2.41x | 2.2 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0478275 | 49.305 | 42.697 | +0.56% | -0.51% | 1.92x | 0.4 | 2026-12-13T16:46:30.520337+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 73.424 | 60.92 | -0.38% | 2.94x |
| 2 | UNI/USD | 65.474 | 3.9352 | -0.54% | 9.14x |
| 3 | LIGHTER/USD | 62.975 | 2.09 | -0.71% | 3.36x |
| 4 | VVV/USD | 62.566 | 23.067 | -0.07% | 2.33x |
| 5 | DGAI/USD | 61.463 | 0.85285 | -0.10% | 1.07x |
| 6 | NEAR/USD | 59.955 | 2.5006 | -0.18% | 1.23x |
| 7 | ZEC/USD | 58.411 | 720.02 | -0.39% | 1.64x |
| 8 | ETH/USD | 58.300 | 1466.44 | -0.46% | 2.60x |
| 9 | XRP/USD | 58.278 | 0.78153 | -0.04% | 7.27x |
| 10 | SOL/USD | 57.439 | 57.36 | -0.16% | 2.66x |
| 11 | XDG/USD | 42.697 | 0.0478275 | -0.51% | 1.92x |
| 12 | TRX/USD | 42.679 | 0.276067 | -0.12% | 2.41x |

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

- Persisted scans: 4023; predictions: 38504; observations: 2434202.
- Matured sampled outcomes across 1/6/24/48h: 113155; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 961 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49135439167 · **Generation:** 4023 · **Legacy run:** 49135439167
**Main quote time:** 2026-12-13T16:46:38.351668+00:00 · **Legacy report time:** 2026-12-13T16:47:20.453475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 60.92 | 86.54 | -0.38% | 2.94x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.9352 | 77.79 | -0.54% | 9.14x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 23.067 | 75.51 | -0.07% | 2.33x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | LIGHTER/USD | 2.09 | 74.41 | -0.71% | 3.36x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 5 | XRP/USD | 0.78153 | 73.08 | -0.04% | 7.27x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 57.36 | 71.66 | -0.16% | 2.66x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1466.44 | 70.99 | -0.46% | 2.60x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | ZEC/USD | 720.02 | 62.83 | -0.39% | 1.64x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD | 0.85285 | 61.65 | -0.10% | 1.07x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 10 | NEAR/USD | 2.5006 | 61.30 | -0.18% | 1.23x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | TRX/USD | 0.276067 | 56.21 | -0.12% | 2.41x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.0478275 | 49.31 | -0.51% | 1.92x | MODERATE 45/100 | HIGH 61/100 | Watch |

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
