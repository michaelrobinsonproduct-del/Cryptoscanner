# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T16:46:37.631192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53001322729
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d79670bf314c424c8e1906cf4a347c235fc3bfe1 (atomic ledger/results publication)
**Ledger generation:** 6068 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.83 | 95.430 | 93.002 | +5.53% | +0.52% | 0.98x | 1.4 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ACU/USD | 0.1114 | 83.210 | 71.883 | +5.99% | +3.13% | 0.57x | 9.0 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | STRONG 72/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 1010.29 | 78.251 | 77.238 | +3.79% | +0.33% | 0.94x | 8.6 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003575 | 74.311 | 65.409 | +2.67% | +0.82% | 1.48x | 8.4 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07626 | 73.611 | 71.207 | +3.63% | -0.90% | 1.69x | 18.4 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | SOMI/USD | 0.1925 | 66.734 | 65.819 | +10.25% | +0.26% | 0.96x | 20.7 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.09845 | 66.360 | 62.547 | +1.15% | +1.31% | 0.72x | 1.0 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | GRASS/USD | 0.3393 | 58.503 | 44.232 | +2.82% | -0.15% | 3.03x | 20.6 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | AERO/USD | 0.4087 | 53.059 | 37.079 | +0.94% | +0.20% | 7.40x | 9.8 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.956 | 52.857 | 57.084 | +4.39% | +0.60% | 0.28x | 12.6 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | EIGEN/USD | 0.0681 | 47.983 | 28.539 | +0.59% | +0.89% | 3.81x | 14.7 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PAXG/USD | 3554.71 | 45.451 | 50.765 | +1.36% | +0.12% | 0.41x | 2.3 | 2026-12-31T16:46:31.174407+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 93.002 | 69.83 | +0.52% | 0.98x |
| 2 | ZEC/USD | 77.238 | 1010.29 | +0.33% | 0.94x |
| 3 | ACU/USD | 71.883 | 0.1114 | +3.13% | 0.57x |
| 4 | STRK/USD | 71.207 | 0.07626 | -0.90% | 1.69x |
| 5 | SOMI/USD | 65.819 | 0.1925 | +0.26% | 0.96x |
| 6 | PUMP/USD | 65.409 | 0.003575 | +0.82% | 1.48x |
| 7 | CC/USD | 62.547 | 0.09845 | +1.31% | 0.72x |
| 8 | ATOM/USD | 57.084 | 0.956 | +0.60% | 0.28x |
| 9 | PAXG/USD | 50.765 | 3554.71 | +0.12% | 0.41x |
| 10 | GRASS/USD | 44.232 | 0.3393 | -0.15% | 3.03x |
| 11 | AERO/USD | 37.079 | 0.4087 | +0.20% | 7.40x |
| 12 | EIGEN/USD | 28.539 | 0.0681 | +0.89% | 3.81x |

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

- Persisted scans: 6068; predictions: 58836; observations: 3664683.
- Matured sampled outcomes across 1/6/24/48h: 181315; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1278 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53001322729 · **Generation:** 6068 · **Legacy run:** 53001322729
**Main quote time:** 2026-12-31T16:46:37.631192+00:00 · **Legacy report time:** 2026-12-31T16:47:27.535897+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.83 | 95.43 | +0.52% | 0.98x | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | ACU/USD | 0.1114 | 83.21 | +3.13% | 0.57x | STRONG 72/100 | EXTREME 85/100 | Do nothing |
| 3 | ZEC/USD | 1010.29 | 78.25 | +0.33% | 0.94x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003575 | 74.31 | +0.82% | 1.48x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD | 0.07626 | 73.61 | -0.90% | 1.69x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | SOMI/USD | 0.1925 | 66.73 | +0.26% | 0.96x | MODERATE 53/100 | EXTREME 86/100 | Do nothing |
| 7 | CC/USD | 0.09845 | 66.36 | +1.31% | 0.72x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | GRASS/USD | 0.3393 | 58.50 | -0.15% | 3.03x | MODERATE 49/100 | VERY_HIGH 78/100 | Watch |
| 9 | AERO/USD | 0.4087 | 53.06 | +0.20% | 7.40x | STRONG 72/100 | HIGH 60/100 | Watch |
| 10 | ATOM/USD | 0.956 | 52.86 | +0.60% | 0.28x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 11 | EIGEN/USD | 0.0681 | 47.98 | +0.89% | 3.81x | STRONG 74/100 | HIGH 66/100 | Watch |
| 12 | PAXG/USD | 3554.71 | 45.45 | +0.12% | 0.41x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TURBO/USD | 0.0005178 | 85.35 | +1.76% | 4.10x | 4392 | STRONG 83/100 | VERY_HIGH 82/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003573 | 70.29 | +0.82% | 1.48x | 7749 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
