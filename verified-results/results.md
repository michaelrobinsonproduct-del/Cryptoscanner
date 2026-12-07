# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:32:21.830613+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47722741956
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9becf8eac124fc2d8cd17ea94731cd2184ff338c (atomic ledger/results publication)
**Ledger generation:** 3317 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.05059 | 82.171 | 62.986 | +1.42% | +0.84% | 3.97x | 4.0 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.77263 | 63.788 | 58.057 | +0.45% | +0.04% | 1.55x | 0.1 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | QNT/USD | 120.42 | 62.210 | 54.339 | +0.33% | -1.43% | 20.34x | 3.3 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | PEPE/USD | 3.558e-06 | 59.596 | 60.554 | +1.40% | +0.31% | 0.75x | 8.4 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEAQ/USD | 0.02116 | 55.101 | 32.106 | +0.52% | +1.68% | 2.46x | 4.7 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ESPORTS/USD | 0.00808 | 54.519 | 36.990 | +1.64% | +7.12% | 0.25x | 12.4 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 91/100 | Do nothing | WATCH |
| 7 | LTC/USD | 34.82 | 51.151 | 54.952 | +0.40% | -0.51% | 0.88x | 5.7 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5235 | 50.847 | 36.133 | +0.31% | -0.06% | 2.66x | 1.9 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04551 | 46.659 | 42.522 | +0.29% | -0.22% | 1.52x | 6.6 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AAVE/USD | 85.69 | 45.585 | 43.597 | +0.54% | +0.19% | 1.11x | 5.8 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CAP/USD | 0.085539 | 45.062 | 32.347 | +0.65% | +0.17% | 2.19x | 6.2 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0165 | 42.121 | 48.198 | +0.30% | +0.20% | 0.29x | 5.2 | 2026-12-07T00:32:15.043632+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HBAR/USD | 62.986 | 0.05059 | +0.84% | 3.97x |
| 2 | PEPE/USD | 60.554 | 3.558e-06 | +0.31% | 0.75x |
| 3 | XRP/USD | 58.057 | 0.77263 | +0.04% | 1.55x |
| 4 | LTC/USD | 54.952 | 34.82 | -0.51% | 0.88x |
| 5 | QNT/USD | 54.339 | 120.42 | -1.43% | 20.34x |
| 6 | UNI/USD | 48.198 | 4.0165 | +0.20% | 0.29x |
| 7 | AAVE/USD | 43.597 | 85.69 | +0.19% | 1.11x |
| 8 | NIGHT/USD | 42.522 | 0.04551 | -0.22% | 1.52x |
| 9 | ESPORTS/USD | 36.990 | 0.00808 | +7.12% | 0.25x |
| 10 | DOT/USD | 36.133 | 0.5235 | -0.06% | 2.66x |
| 11 | CAP/USD | 32.347 | 0.085539 | +0.17% | 2.19x |
| 12 | PEAQ/USD | 32.106 | 0.02116 | +1.68% | 2.46x |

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

- Persisted scans: 3317; predictions: 30760; observations: 2011800.
- Matured sampled outcomes across 1/6/24/48h: 86684; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 592 (sampled only; not a success-rate estimate).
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

**Writer:** 47722741956 · **Generation:** 3317 · **Legacy run:** 47722741956
**Main quote time:** 2026-12-07T00:32:21.830613+00:00 · **Legacy report time:** 2026-12-07T00:32:54.655884+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.05059 | 82.17 | +0.84% | 3.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD | 0.77263 | 63.79 | +0.04% | 1.55x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 3 | QNT/USD | 120.42 | 62.21 | -1.43% | 20.34x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 4 | PEPE/USD | 3.558e-06 | 59.60 | +0.31% | 0.75x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEAQ/USD | 0.02116 | 55.10 | +1.68% | 2.46x | STRONG 83/100 | HIGH 67/100 | Watch |
| 6 | ESPORTS/USD | 0.00808 | 54.52 | +7.12% | 0.25x | MODERATE 52/100 | EXTREME 91/100 | Do nothing |
| 7 | LTC/USD | 34.82 | 51.15 | -0.51% | 0.88x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | DOT/USD | 0.5235 | 50.85 | -0.06% | 2.66x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | NIGHT/USD | 0.04551 | 46.66 | -0.22% | 1.52x | WEAK 43/100 | HIGH 61/100 | Watch |
| 10 | AAVE/USD | 85.69 | 45.58 | +0.19% | 1.11x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | CAP/USD | 0.085539 | 45.06 | +0.17% | 2.19x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 12 | UNI/USD | 4.0165 | 42.12 | +0.20% | 0.29x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.05059 | 71.69 | +0.84% | 3.97x | 19467 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
