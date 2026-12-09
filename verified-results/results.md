# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:54:53.130722+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48199455278
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5f9a0755ffcb17f75fc0c641736e4740aad3761a (atomic ledger/results publication)
**Ledger generation:** 3476 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 59.62 | 73.455 | 57.701 | +0.51% | +0.15% | 5.70x | 1.7 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.29 | 66.601 | 56.553 | +0.33% | +0.18% | 1.92x | 1.5 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.112 | 61.892 | 60.732 | +2.10% | -0.09% | 1.16x | 17.9 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 149.8915 | 59.889 | 47.579 | +0.33% | -0.00% | 2.23x | 5.8 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1432.56 | 56.950 | 57.014 | +0.29% | +0.17% | 0.91x | 0.1 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 47488.6 | 55.873 | 57.873 | +0.41% | +0.30% | 0.65x | 0.0 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 59.96 | 54.998 | 57.450 | +0.47% | +0.17% | 0.67x | 1.7 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04478 | 50.719 | 47.533 | +0.86% | +0.49% | 1.07x | 2.2 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.128039 | 48.932 | 56.197 | +0.41% | +0.16% | 0.20x | 3.3 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.12205 | 48.596 | 51.476 | +0.64% | +0.31% | 0.55x | 2.1 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | UNI/USD | 3.8672 | 41.188 | 37.912 | +0.57% | +0.25% | 1.20x | 3.6 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.728e-06 | 38.696 | 48.424 | +0.78% | -0.03% | 0.04x | 5.4 | 2026-12-09T00:54:43.784924+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 60.732 | 0.112 | -0.09% | 1.16x |
| 2 | XBT/USD | 57.873 | 47488.6 | +0.30% | 0.65x |
| 3 | HYPE/USD | 57.701 | 59.62 | +0.15% | 5.70x |
| 4 | SOL/USD | 57.450 | 59.96 | +0.17% | 0.67x |
| 5 | ETH/USD | 57.014 | 1432.56 | +0.17% | 0.91x |
| 6 | LINK/USD | 56.553 | 7.29 | +0.18% | 1.92x |
| 7 | ADA/USD | 56.197 | 0.128039 | +0.16% | 0.20x |
| 8 | XLM/USD | 51.476 | 0.12205 | +0.31% | 0.55x |
| 9 | PEPE/USD | 48.424 | 3.728e-06 | -0.03% | 0.04x |
| 10 | TAO/USD | 47.579 | 149.8915 | -0.00% | 2.23x |
| 11 | NIGHT/USD | 47.533 | 0.04478 | +0.49% | 1.07x |
| 12 | UNI/USD | 37.912 | 3.8672 | +0.25% | 1.20x |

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

- Persisted scans: 3476; predictions: 32623; observations: 2107405.
- Matured sampled outcomes across 1/6/24/48h: 92246; gap abstentions: 35185. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48199455278 · **Generation:** 3476 · **Legacy run:** 48199455278
**Main quote time:** 2026-12-09T00:54:53.130722+00:00 · **Legacy report time:** 2026-12-09T00:55:19.033233+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 59.62 | 73.45 | +0.15% | 5.70x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.29 | 66.60 | +0.18% | 1.92x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.112 | 61.89 | -0.09% | 1.16x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 149.8915 | 59.89 | -0.00% | 2.23x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1432.56 | 56.95 | +0.17% | 0.91x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 47488.6 | 55.87 | +0.30% | 0.65x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 59.96 | 55.00 | +0.17% | 0.67x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.04478 | 50.72 | +0.49% | 1.07x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.128039 | 48.93 | +0.16% | 0.20x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.12205 | 48.60 | +0.31% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | UNI/USD | 3.8672 | 41.19 | +0.25% | 1.20x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 12 | PEPE/USD | 3.728e-06 | 38.70 | -0.03% | 0.04x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47432.7 | 56.50 | +0.07% | 1.20x | 134066 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 2 | LINK/USD ⭐ | 7.28484 | 51.39 | +0.11% | 2.09x | 5922 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
