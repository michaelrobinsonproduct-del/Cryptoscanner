# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T03:09:50.915183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51497079024
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 744ddac2030dacd270b2df0da21f6badf509a4e7 (atomic ledger/results publication)
**Ledger generation:** 5227 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1530.35 | 66.271 | 57.630 | +0.38% | -0.17% | 1.95x | 0.1 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.08015 | 61.208 | 43.252 | +1.46% | +0.59% | 2.75x | 5.0 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1714 | 56.843 | 29.852 | +1.96% | +2.40% | 70.65x | 29.3 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | TAO/USD | 170.8237 | 56.582 | 58.927 | +1.22% | -0.14% | 0.84x | 9.2 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | UNI/USD | 4.3877 | 50.954 | 38.149 | +0.68% | -0.20% | 2.38x | 4.1 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 6 | VVV/USD | 32.606 | 43.844 | 48.000 | +0.64% | +0.45% | 0.36x | 7.4 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDC/USD | 0.02521 | 36.100 | 28.352 | +0.44% | +0.32% | 1.62x | 11.9 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16316 | 35.030 | 41.319 | +0.97% | -0.05% | 0.40x | 8.0 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.76668 | 33.837 | 41.853 | +0.73% | -0.19% | 0.29x | 2.7 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.11688 | 27.188 | 29.859 | +0.68% | +0.34% | 0.56x | 20.6 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | KAS/USD | 0.02287 | 17.939 | 25.328 | +0.31% | -0.17% | 0.35x | 17.5 | 2026-12-24T03:09:44.087106+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 58.927 | 170.8237 | -0.14% | 0.84x |
| 2 | ETH/USD | 57.630 | 1530.35 | -0.17% | 1.95x |
| 3 | VVV/USD | 48.000 | 32.606 | +0.45% | 0.36x |
| 4 | CC/USD | 43.252 | 0.08015 | +0.59% | 2.75x |
| 5 | LINK/USD | 41.853 | 7.76668 | -0.19% | 0.29x |
| 6 | ONDO/USD | 41.319 | 0.16316 | -0.05% | 0.40x |
| 7 | UNI/USD | 38.149 | 4.3877 | -0.20% | 2.38x |
| 8 | USELESS/USD | 29.859 | 0.11688 | +0.34% | 0.56x |
| 9 | XTEN/USD | 29.852 | 0.1714 | +2.40% | 70.65x |
| 10 | XDC/USD | 28.352 | 0.02521 | +0.32% | 1.62x |
| 11 | KAS/USD | 25.328 | 0.02287 | -0.17% | 0.35x |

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

- Persisted scans: 5227; predictions: 50478; observations: 3156700.
- Matured sampled outcomes across 1/6/24/48h: 149011; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51497079024 · **Generation:** 5227 · **Legacy run:** 51497079024
**Main quote time:** 2026-12-24T03:09:50.915183+00:00 · **Legacy report time:** 2026-12-24T03:10:40.499270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1530.35 | 66.27 | -0.17% | 1.95x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.08015 | 61.21 | +0.59% | 2.75x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | XTEN/USD | 0.1714 | 56.84 | +2.40% | 70.65x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 4 | TAO/USD ⭐ | 170.8237 | 56.58 | -0.14% | 0.84x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | UNI/USD | 4.3877 | 50.95 | -0.20% | 2.38x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 6 | VVV/USD | 32.606 | 43.84 | +0.45% | 0.36x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDC/USD | 0.02521 | 36.10 | +0.32% | 1.62x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 8 | ONDO/USD | 0.16316 | 35.03 | -0.05% | 0.40x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.76668 | 33.84 | -0.19% | 0.29x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | USELESS/USD | 0.11688 | 27.19 | +0.34% | 0.56x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 11 | KAS/USD | 0.02287 | 17.94 | -0.17% | 0.35x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.4188 | 82.02 | +2.55% | 2.96x | 2063 | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 170.6302 | 59.62 | +0.46% | 10.39x | 9835 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0498255 | 52.58 | +0.07% | 1.24x | 9695 | MODERATE 51/100 | HIGH 62/100 | Watch |
| 4 | CC/USD ⭐ | 0.0799 | 51.83 | +0.78% | 4.19x | 5409 | STRONG 91/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
