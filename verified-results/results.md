# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:49:15.761639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46308205802
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** cf2a5a27928fba1fb3f2164f974b9d8a611fb992 (atomic ledger/results publication)
**Ledger generation:** 2351 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.2 | 94.659 | 81.912 | +3.95% | +0.02% | 2.27x | 1.5 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05507 | 90.066 | 83.403 | +4.58% | +0.55% | 1.39x | 7.3 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZRO/USD | 1.142 | 88.600 | 72.722 | +7.74% | +0.18% | 2.90x | 17.5 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.05077 | 82.332 | 67.978 | +8.46% | +0.55% | 2.16x | 15.7 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ETH/USD | 1662.93 | 76.630 | 62.144 | +1.02% | -0.10% | 5.30x | 0.1 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0577207 | 75.915 | 62.636 | +1.79% | -0.30% | 2.48x | 0.5 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 745.3 | 72.830 | 78.899 | +3.62% | -0.20% | 0.49x | 2.9 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.504e-06 | 70.713 | 68.559 | +3.79% | -0.14% | 1.29x | 5.7 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.94278 | 69.581 | 57.313 | +0.38% | -0.16% | 2.30x | 0.6 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 71.89 | 68.135 | 68.308 | +2.00% | -0.25% | 1.11x | 1.4 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1178 | 67.248 | 71.832 | +10.71% | -0.51% | 0.80x | 8.5 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | TAO/USD | 186.2668 | 63.890 | 66.789 | +2.45% | -0.28% | 0.85x | 8.7 | 2026-11-29T20:49:07.443669+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.403 | 0.05507 | +0.55% | 1.39x |
| 2 | HYPE/USD | 81.912 | 65.2 | +0.02% | 2.27x |
| 3 | ZEC/USD | 78.899 | 745.3 | -0.20% | 0.49x |
| 4 | ZRO/USD | 72.722 | 1.142 | +0.18% | 2.90x |
| 5 | PONS/USD | 71.832 | 0.1178 | -0.51% | 0.80x |
| 6 | PEPE/USD | 68.559 | 3.504e-06 | -0.14% | 1.29x |
| 7 | SOL/USD | 68.308 | 71.89 | -0.25% | 1.11x |
| 8 | TRUST/USD | 67.978 | 0.05077 | +0.55% | 2.16x |
| 9 | TAO/USD | 66.789 | 186.2668 | -0.28% | 0.85x |
| 10 | XDG/USD | 62.636 | 0.0577207 | -0.30% | 2.48x |
| 11 | ETH/USD | 62.144 | 1662.93 | -0.10% | 5.30x |
| 12 | XRP/USD | 57.313 | 0.94278 | -0.16% | 2.30x |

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

- Persisted scans: 2351; predictions: 20625; observations: 1424173.
- Matured sampled outcomes across 1/6/24/48h: 52411; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46308205802 · **Generation:** 2351 · **Legacy run:** 46308205802
**Main quote time:** 2026-11-29T20:49:15.761639+00:00 · **Legacy report time:** 2026-11-29T20:50:20.496798+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.2 | 94.66 | +0.02% | 2.27x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05507 | 90.07 | +0.55% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZRO/USD | 1.142 | 88.60 | +0.18% | 2.90x | STRONG 84/100 | HIGH 66/100 | Watch |
| 4 | TRUST/USD | 0.05077 | 82.33 | +0.55% | 2.16x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 5 | ETH/USD | 1662.93 | 76.63 | -0.10% | 5.30x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0577207 | 75.92 | -0.30% | 2.48x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 745.3 | 72.83 | -0.20% | 0.49x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD | 3.504e-06 | 70.71 | -0.14% | 1.29x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.94278 | 69.58 | -0.16% | 2.30x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 71.89 | 68.13 | -0.25% | 1.11x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | PONS/USD | 0.1178 | 67.25 | -0.51% | 0.80x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 12 | TAO/USD | 186.2668 | 63.89 | -0.28% | 0.85x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.2 | 100.00 | +0.06% | 2.03x | 16968 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05509 | 91.46 | +0.60% | 1.14x | 21477 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | JUP/USD | 0.24969 | 80.52 | +0.25% | 70.95x | 2649 | STRONG 90/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
