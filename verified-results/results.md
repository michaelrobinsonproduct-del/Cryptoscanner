# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T20:20:51.758792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48866707710
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20a4d3754a7ba58bd3c0006cdc02915b5b926f56 (atomic ledger/results publication)
**Ledger generation:** 3828 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.39 | 104.071 | 97.396 | +6.55% | -1.67% | 2.88x | 5.2 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | GRASS/USD | 0.3251 | 97.227 | 75.367 | +6.98% | +1.37% | 5.16x | 18.5 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.025403 | 82.271 | 72.721 | +9.45% | +0.26% | 1.82x | 6.7 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | XLM/USD | 0.121234 | 67.908 | 72.921 | +3.36% | +0.17% | 0.41x | 2.7 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09975 | 64.891 | 73.615 | +3.30% | -1.14% | 0.70x | 9.0 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5356 | 64.869 | 63.789 | +4.75% | +0.83% | 0.69x | 9.8 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5719 | 56.785 | 56.212 | +0.30% | -0.17% | 1.14x | 1.7 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.631 | 47.461 | 39.112 | +0.86% | -0.28% | 1.98x | 3.6 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ATOM/USD | 1.0011 | 44.663 | 31.061 | +0.78% | -0.28% | 4.40x | 11.0 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5379 | 41.173 | 39.155 | +0.90% | -0.41% | 1.41x | 3.7 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PAXG/USD | 3695.07 | 40.310 | 50.243 | +1.27% | -0.00% | 0.01x | 0.0 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.65206 | 38.190 | 41.800 | +0.47% | -0.05% | 0.66x | 2.0 | 2026-12-11T20:20:44.726059+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.396 | 38.39 | -1.67% | 2.88x |
| 2 | GRASS/USD | 75.367 | 0.3251 | +1.37% | 5.16x |
| 3 | ALGO/USD | 73.615 | 0.09975 | -1.14% | 0.70x |
| 4 | XLM/USD | 72.921 | 0.121234 | +0.17% | 0.41x |
| 5 | SENT/USD | 72.721 | 0.025403 | +0.26% | 1.82x |
| 6 | PEARL/USD | 63.789 | 1.5356 | +0.83% | 0.69x |
| 7 | SUI/USD | 56.212 | 0.5719 | -0.17% | 1.14x |
| 8 | PAXG/USD | 50.243 | 3695.07 | -0.00% | 0.01x |
| 9 | AUD/USD | 41.800 | 0.65206 | -0.05% | 0.66x |
| 10 | DOT/USD | 39.155 | 0.5379 | -0.41% | 1.41x |
| 11 | AVAX/USD | 39.112 | 5.631 | -0.28% | 1.98x |
| 12 | ATOM/USD | 31.061 | 1.0011 | -0.28% | 4.40x |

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

- Persisted scans: 3828; predictions: 36187; observations: 2316927.
- Matured sampled outcomes across 1/6/24/48h: 103958; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 736 (sampled only; not a success-rate estimate).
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

**Writer:** 48866707710 · **Generation:** 3828 · **Legacy run:** 48866707710
**Main quote time:** 2026-12-11T20:20:51.758792+00:00 · **Legacy report time:** 2026-12-11T20:21:43.982737+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.39 | 104.07 | -1.67% | 2.88x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | GRASS/USD ⭐ | 0.3251 | 97.23 | +1.37% | 5.16x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.025403 | 82.27 | +0.26% | 1.82x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 4 | XLM/USD | 0.121234 | 67.91 | +0.17% | 0.41x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.09975 | 64.89 | -1.14% | 0.70x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 6 | PEARL/USD | 1.5356 | 64.87 | +0.83% | 0.69x | MODERATE 62/100 | VERY_HIGH 75/100 | Watch |
| 7 | SUI/USD | 0.5719 | 56.78 | -0.17% | 1.14x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | AVAX/USD | 5.631 | 47.46 | -0.28% | 1.98x | WEAK 44/100 | HIGH 66/100 | Watch |
| 9 | ATOM/USD | 1.0011 | 44.66 | -0.28% | 4.40x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 10 | DOT/USD | 0.5379 | 41.17 | -0.41% | 1.41x | WEAK 41/100 | HIGH 66/100 | Watch |
| 11 | PAXG/USD | 3695.07 | 40.31 | -0.00% | 0.01x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AUD/USD | 0.65206 | 38.19 | -0.05% | 0.66x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3254 | 87.88 | +1.37% | 5.16x | 3027 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.025403 | 75.55 | +0.26% | 1.82x | 5547 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** GRASS/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
