# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:07:02.583027+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49646024326
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4bb12be3877369b48e9f7c72906f5a407fa6812 (atomic ledger/results publication)
**Ledger generation:** 4294 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.107 | 87.287 | 91.234 | +7.37% | -0.22% | 0.72x | 6.5 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09899 | 87.018 | 95.450 | +8.78% | -0.45% | 0.38x | 9.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.3584 | 85.686 | 73.090 | +2.74% | -0.48% | 2.55x | 2.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04484 | 81.042 | 76.817 | +5.93% | +1.22% | 0.81x | 18.0 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.48 | 78.715 | 82.841 | +4.20% | -0.28% | 0.73x | 3.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.6116 | 75.464 | 72.863 | +10.82% | -1.79% | 2.15x | 17.4 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07336 | 71.414 | 72.001 | +4.87% | +0.67% | 0.60x | 4.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75562 | 65.988 | 64.550 | +1.37% | +0.04% | 1.12x | 0.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CRV/USD | 0.12356 | 64.708 | 72.659 | +5.98% | -0.07% | 0.24x | 11.3 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.06404 | 58.219 | 69.175 | +2.53% | -0.88% | 0.34x | 7.0 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1402.72 | 57.957 | 64.658 | +1.38% | -0.08% | 0.37x | 0.1 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3686.35 | 56.859 | 42.348 | +1.20% | -0.10% | 3.99x | 0.0 | 2026-12-15T21:06:53.956313+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.450 | 0.09899 | -0.45% | 0.38x |
| 2 | VVV/USD | 91.234 | 23.107 | -0.22% | 0.72x |
| 3 | HYPE/USD | 82.841 | 63.48 | -0.28% | 0.73x |
| 4 | STRK/USD | 76.817 | 0.04484 | +1.22% | 0.81x |
| 5 | NEAR/USD | 73.090 | 2.3584 | -0.48% | 2.55x |
| 6 | PEARL/USD | 72.863 | 1.6116 | -1.79% | 2.15x |
| 7 | CRV/USD | 72.659 | 0.12356 | -0.07% | 0.24x |
| 8 | CC/USD | 72.001 | 0.07336 | +0.67% | 0.60x |
| 9 | LINK/USD | 69.175 | 7.06404 | -0.88% | 0.34x |
| 10 | ETH/USD | 64.658 | 1402.72 | -0.08% | 0.37x |
| 11 | XRP/USD | 64.550 | 0.75562 | +0.04% | 1.12x |
| 12 | PAXG/USD | 42.348 | 3686.35 | -0.10% | 3.99x |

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

- Persisted scans: 4294; predictions: 41440; observations: 2596657.
- Matured sampled outcomes across 1/6/24/48h: 122549; gap abstentions: 38399. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49646024326 · **Generation:** 4294 · **Legacy run:** 49646024326
**Main quote time:** 2026-12-15T21:07:02.583027+00:00 · **Legacy report time:** 2026-12-15T21:07:28.488778+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.107 | 87.29 | -0.22% | 0.72x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | ALGO/USD | 0.09899 | 87.02 | -0.45% | 0.38x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.3584 | 85.69 | -0.48% | 2.55x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.04484 | 81.04 | +1.22% | 0.81x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD | 63.48 | 78.71 | -0.28% | 0.73x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEARL/USD | 1.6116 | 75.46 | -1.79% | 2.15x | MODERATE 63/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CC/USD | 0.07336 | 71.41 | +0.67% | 0.60x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.75562 | 65.99 | +0.04% | 1.12x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | CRV/USD | 0.12356 | 64.71 | -0.07% | 0.24x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 10 | LINK/USD | 7.06404 | 58.22 | -0.88% | 0.34x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1402.72 | 57.96 | -0.08% | 0.37x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PAXG/USD | 3686.35 | 56.86 | -0.10% | 3.99x | MODERATE 58/100 | HIGH 66/100 | Watch |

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
