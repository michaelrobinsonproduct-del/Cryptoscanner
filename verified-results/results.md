# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T01:45:56.310127+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51878769142
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0438b3d0e4825d6cd0cb18c8907732e703766480 (atomic ledger/results publication)
**Ledger generation:** 5429 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.8034 | 74.250 | 63.602 | +2.92% | +0.10% | 2.01x | 8.9 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 815.64 | 63.703 | 57.024 | +0.59% | +0.22% | 1.56x | 4.2 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2775 | 57.737 | 50.450 | +0.92% | -0.28% | 1.87x | 3.1 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 413.1 | 56.179 | 57.083 | +0.61% | +0.17% | 0.82x | 4.4 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5895 | 55.321 | 53.100 | +0.32% | -0.17% | 1.31x | 1.7 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CAP/USD | 0.10806 | 54.971 | 56.546 | +3.13% | +0.53% | 0.58x | 7.6 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.08988 | 45.581 | 48.858 | +1.32% | +0.58% | 0.38x | 2.2 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1315 | 39.801 | 41.313 | +1.23% | -0.08% | 0.89x | 15.2 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.965e-06 | 37.271 | 42.752 | +1.23% | -0.10% | 0.50x | 5.0 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ICP/USD | 1.478 | 34.809 | 31.991 | +0.27% | -0.47% | 1.52x | 6.8 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | WEAK 37/100 | HIGH 66/100 | Watch | WATCH |
| 11 | VVV/USD | 32.641 | 33.168 | 40.417 | +0.61% | +0.26% | 0.15x | 3.7 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04749 | 24.465 | 33.532 | +0.32% | -0.25% | 0.22x | 4.2 | 2026-12-26T01:45:49.901807+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 63.602 | 178.8034 | +0.10% | 2.01x |
| 2 | XMR/USD | 57.083 | 413.1 | +0.17% | 0.82x |
| 3 | ZEC/USD | 57.024 | 815.64 | +0.22% | 1.56x |
| 4 | CAP/USD | 56.546 | 0.10806 | +0.53% | 0.58x |
| 5 | SUI/USD | 53.100 | 0.5895 | -0.17% | 1.31x |
| 6 | NEAR/USD | 50.450 | 2.2775 | -0.28% | 1.87x |
| 7 | CC/USD | 48.858 | 0.08988 | +0.58% | 0.38x |
| 8 | PEPE/USD | 42.752 | 3.965e-06 | -0.10% | 0.50x |
| 9 | ENA/USD | 41.313 | 0.1315 | -0.08% | 0.89x |
| 10 | VVV/USD | 40.417 | 32.641 | +0.26% | 0.15x |
| 11 | HBAR/USD | 33.532 | 0.04749 | -0.25% | 0.22x |
| 12 | ICP/USD | 31.991 | 1.478 | -0.47% | 1.52x |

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

- Persisted scans: 5429; predictions: 52799; observations: 3278497.
- Matured sampled outcomes across 1/6/24/48h: 157875; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51878769142 · **Generation:** 5429 · **Legacy run:** 51878769142
**Main quote time:** 2026-12-26T01:45:56.310127+00:00 · **Legacy report time:** 2026-12-26T01:46:18.498185+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.8034 | 74.25 | +0.10% | 2.01x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 815.64 | 63.70 | +0.22% | 1.56x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.2775 | 57.74 | -0.28% | 1.87x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 413.1 | 56.18 | +0.17% | 0.82x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD | 0.5895 | 55.32 | -0.17% | 1.31x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | CAP/USD | 0.10806 | 54.97 | +0.53% | 0.58x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.08988 | 45.58 | +0.58% | 0.38x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | ENA/USD | 0.1315 | 39.80 | -0.08% | 0.89x | WEAK 20/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | PEPE/USD | 3.965e-06 | 37.27 | -0.10% | 0.50x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ICP/USD | 1.478 | 34.81 | -0.47% | 1.52x | WEAK 37/100 | HIGH 66/100 | Watch |
| 11 | VVV/USD | 32.641 | 33.17 | +0.26% | 0.15x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04749 | 24.47 | -0.25% | 0.22x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.6054 | 70.60 | +0.10% | 2.01x | 7426 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 815.39 | 53.72 | +0.22% | 1.56x | 30871 | STRONG 82/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
