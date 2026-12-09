# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T18:24:29.676704+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48372423751
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8fc40dd59182c6550c0312f95f9e4fb4c76753c4 (atomic ledger/results publication)
**Ledger generation:** 3574 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.37 | 102.710 | 98.421 | +6.83% | +0.17% | 1.34x | 3.2 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 50743.4 | 91.730 | 99.990 | +7.29% | -0.25% | 0.30x | 0.0 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ETH/USD | 1507.34 | 85.875 | 93.662 | +5.53% | -0.14% | 0.29x | 0.1 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07728 | 79.734 | 77.790 | +9.85% | +0.86% | 0.76x | 27.2 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LTC/USD | 36.03 | 79.111 | 74.096 | +3.12% | +0.17% | 1.42x | 2.8 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | VVV/USD | 24.036 | 77.204 | 75.756 | +4.52% | +1.30% | 0.50x | 2.1 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 62.07 | 75.659 | 82.227 | +4.00% | +0.00% | 0.34x | 1.6 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81411 | 70.477 | 77.174 | +3.25% | +0.05% | 0.31x | 1.1 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.13074 | 65.551 | 71.173 | +2.52% | +0.15% | 0.36x | 3.0 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.45525 | 65.547 | 70.665 | +2.60% | +0.02% | 0.48x | 5.1 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0492957 | 57.645 | 65.800 | +1.59% | +0.06% | 0.15x | 0.6 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 459.98 | 53.301 | 58.359 | +3.15% | -0.14% | 0.56x | 2.0 | 2026-12-09T18:24:22.309142+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50743.4 | -0.25% | 0.30x |
| 2 | HYPE/USD | 98.421 | 63.37 | +0.17% | 1.34x |
| 3 | ETH/USD | 93.662 | 1507.34 | -0.14% | 0.29x |
| 4 | SOL/USD | 82.227 | 62.07 | +0.00% | 0.34x |
| 5 | TRUST/USD | 77.790 | 0.07728 | +0.86% | 0.76x |
| 6 | XRP/USD | 77.174 | 0.81411 | +0.05% | 0.31x |
| 7 | VVV/USD | 75.756 | 24.036 | +1.30% | 0.50x |
| 8 | LTC/USD | 74.096 | 36.03 | +0.17% | 1.42x |
| 9 | ADA/USD | 71.173 | 0.13074 | +0.15% | 0.36x |
| 10 | LINK/USD | 70.665 | 7.45525 | +0.02% | 0.48x |
| 11 | XDG/USD | 65.800 | 0.0492957 | +0.06% | 0.15x |
| 12 | BNB/USD | 58.359 | 459.98 | -0.14% | 0.56x |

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

- Persisted scans: 3574; predictions: 33616; observations: 2165818.
- Matured sampled outcomes across 1/6/24/48h: 94315; gap abstentions: 36421. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48372423751 · **Generation:** 3574 · **Legacy run:** 48372423751
**Main quote time:** 2026-12-09T18:24:29.676704+00:00 · **Legacy report time:** 2026-12-09T18:25:06.676712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.37 | 102.71 | +0.17% | 1.34x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 50743.4 | 91.73 | -0.25% | 0.30x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | ETH/USD | 1507.34 | 85.88 | -0.14% | 0.29x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUST/USD | 0.07728 | 79.73 | +0.86% | 0.76x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 5 | LTC/USD ⭐ | 36.03 | 79.11 | +0.17% | 1.42x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | VVV/USD | 24.036 | 77.20 | +1.30% | 0.50x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 62.07 | 75.66 | +0.00% | 0.34x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.81411 | 70.48 | +0.05% | 0.31x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.13074 | 65.55 | +0.15% | 0.36x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.45525 | 65.55 | +0.02% | 0.48x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0492957 | 57.65 | +0.06% | 0.15x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 459.98 | 53.30 | -0.14% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.04 | 80.76 | +0.31% | 1.49x | 13108 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | AAVE/USD | 91.4 | 78.83 | +0.07% | 1.08x | 6442 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | AERO/USD | 0.3379 | 75.51 | +0.30% | 1.60x | 3278 | STRONG 78/100 | HIGH 66/100 | Consider small entry |
| 4 | DGAI/USD | 0.76335 | 73.15 | +0.07% | 1.03x | 40190 | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
