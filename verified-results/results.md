# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T06:46:13.489676+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51527788898
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 46feec2feb07da4e66b6edc83109dd8566fd9fb1 (atomic ledger/results publication)
**Ledger generation:** 5247 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2194 | 64.338 | 53.579 | +0.28% | +0.03% | 2.06x | 5.9 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08222 | 62.238 | 62.506 | +4.08% | +0.61% | 0.67x | 3.7 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | ZEC/USD | 722.86 | 61.993 | 63.388 | +1.56% | -0.04% | 0.88x | 5.1 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1544.99 | 59.312 | 63.835 | +1.34% | -0.11% | 0.60x | 1.1 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 47728.7 | 58.535 | 65.773 | +1.54% | -0.15% | 0.35x | 0.0 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.78662 | 58.489 | 66.102 | +1.60% | -0.33% | 0.41x | 0.1 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 69.07 | 57.505 | 63.934 | +1.38% | +0.19% | 0.26x | 1.4 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PAXG/USD | 3629.44 | 57.414 | 42.527 | +1.01% | -0.02% | 12.78x | 0.0 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 9 | LINK/USD | 7.75617 | 55.197 | 42.572 | +0.59% | +0.00% | 2.26x | 1.0 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 170.174 | 52.589 | 60.833 | +0.83% | -0.38% | 0.37x | 0.0 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0501148 | 51.826 | 60.263 | +0.76% | -0.29% | 0.30x | 0.1 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SOL/USD | 59.55 | 49.969 | 58.775 | +0.66% | -0.30% | 0.27x | 1.7 | 2026-12-24T06:46:05.182434+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 66.102 | 0.78662 | -0.33% | 0.41x |
| 2 | XBT/USD | 65.773 | 47728.7 | -0.15% | 0.35x |
| 3 | HYPE/USD | 63.934 | 69.07 | +0.19% | 0.26x |
| 4 | ETH/USD | 63.835 | 1544.99 | -0.11% | 0.60x |
| 5 | ZEC/USD | 63.388 | 722.86 | -0.04% | 0.88x |
| 6 | CC/USD | 62.506 | 0.08222 | +0.61% | 0.67x |
| 7 | TAO/USD | 60.833 | 170.174 | -0.38% | 0.37x |
| 8 | XDG/USD | 60.263 | 0.0501148 | -0.29% | 0.30x |
| 9 | SOL/USD | 58.775 | 59.55 | -0.30% | 0.27x |
| 10 | NEAR/USD | 53.579 | 2.2194 | +0.03% | 2.06x |
| 11 | LINK/USD | 42.572 | 7.75617 | +0.00% | 2.26x |
| 12 | PAXG/USD | 42.527 | 3629.44 | -0.02% | 12.78x |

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

- Persisted scans: 5247; predictions: 50706; observations: 3168754.
- Matured sampled outcomes across 1/6/24/48h: 149682; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51527788898 · **Generation:** 5247 · **Legacy run:** 51527788898
**Main quote time:** 2026-12-24T06:46:13.489676+00:00 · **Legacy report time:** 2026-12-24T06:47:07.101725+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.2194 | 64.34 | +0.03% | 2.06x | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.08222 | 62.24 | +0.61% | 0.67x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 3 | ZEC/USD | 722.86 | 61.99 | -0.04% | 0.88x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1544.99 | 59.31 | -0.11% | 0.60x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 47728.7 | 58.53 | -0.15% | 0.35x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XRP/USD | 0.78662 | 58.49 | -0.33% | 0.41x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 69.07 | 57.50 | +0.19% | 0.26x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | PAXG/USD | 3629.44 | 57.41 | -0.02% | 12.78x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 9 | LINK/USD | 7.75617 | 55.20 | +0.00% | 2.26x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 170.174 | 52.59 | -0.38% | 0.37x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0501148 | 51.83 | -0.29% | 0.30x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SOL/USD | 59.55 | 49.97 | -0.30% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.04629 | 58.34 | +0.28% | 5.55x | 3360 | STRONG 84/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
