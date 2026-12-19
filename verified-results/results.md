# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T23:07:17.069528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50550952943
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c76a690f9850aa3e016ac1e71cb7f47357cfd80 (atomic ledger/results publication)
**Ledger generation:** 4725 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0501281 | 94.249 | 79.793 | +4.68% | -0.11% | 4.24x | 0.5 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 178.9185 | 92.009 | 98.477 | +8.95% | -0.06% | 0.38x | 3.0 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03871 | 87.854 | 88.118 | +7.89% | +0.23% | 0.86x | 2.6 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 60.23 | 84.924 | 84.990 | +4.40% | +0.00% | 0.99x | 1.7 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LTC/USD | 43.99 | 82.358 | 89.754 | +5.29% | -0.14% | 0.33x | 4.5 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 47144.8 | 82.110 | 77.118 | +3.16% | -0.01% | 1.51x | 0.0 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 379.07 | 81.312 | 92.831 | +5.89% | -1.01% | 0.35x | 6.9 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79367 | 80.553 | 75.967 | +3.07% | -0.15% | 1.53x | 1.0 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6106 | 79.604 | 77.067 | +3.39% | +0.05% | 1.23x | 3.3 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 4.15e-06 | 76.818 | 84.019 | +4.82% | -0.12% | 0.34x | 7.2 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1562.74 | 71.409 | 76.865 | +3.18% | +0.12% | 0.39x | 0.8 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120826 | 68.139 | 70.427 | +2.36% | -0.06% | 0.80x | 2.2 | 2026-12-19T23:07:09.344235+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.477 | 178.9185 | -0.06% | 0.38x |
| 2 | XMR/USD | 92.831 | 379.07 | -1.01% | 0.35x |
| 3 | LTC/USD | 89.754 | 43.99 | -0.14% | 0.33x |
| 4 | NIGHT/USD | 88.118 | 0.03871 | +0.23% | 0.86x |
| 5 | SOL/USD | 84.990 | 60.23 | +0.00% | 0.99x |
| 6 | PEPE/USD | 84.019 | 4.15e-06 | -0.12% | 0.34x |
| 7 | XDG/USD | 79.793 | 0.0501281 | -0.11% | 4.24x |
| 8 | XBT/USD | 77.118 | 47144.8 | -0.01% | 1.51x |
| 9 | SUI/USD | 77.067 | 0.6106 | +0.05% | 1.23x |
| 10 | ETH/USD | 76.865 | 1562.74 | +0.12% | 0.39x |
| 11 | XRP/USD | 75.967 | 0.79367 | -0.15% | 1.53x |
| 12 | XLM/USD | 70.427 | 0.120826 | -0.06% | 0.80x |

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

- Persisted scans: 4725; predictions: 46564; observations: 2855161.
- Matured sampled outcomes across 1/6/24/48h: 137182; gap abstentions: 45050. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50550952943 · **Generation:** 4725 · **Legacy run:** 50550952943
**Main quote time:** 2026-12-19T23:07:17.069528+00:00 · **Legacy report time:** 2026-12-19T23:07:56.144127+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0501281 | 94.25 | -0.11% | 4.24x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 178.9185 | 92.01 | -0.06% | 0.38x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD | 0.03871 | 87.85 | +0.23% | 0.86x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 60.23 | 84.92 | +0.00% | 0.99x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | LTC/USD | 43.99 | 82.36 | -0.14% | 0.33x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 47144.8 | 82.11 | -0.01% | 1.51x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 379.07 | 81.31 | -1.01% | 0.35x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 8 | XRP/USD | 0.79367 | 80.55 | -0.15% | 1.53x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6106 | 79.60 | +0.05% | 1.23x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 4.15e-06 | 76.82 | -0.12% | 0.34x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1562.74 | 71.41 | +0.12% | 0.39x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.120826 | 68.14 | -0.06% | 0.80x | WEAK 39/100 | HIGH 68/100 | Watch |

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
