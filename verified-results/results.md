# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T14:01:56.490885+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50495604645
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4337a9443a620780a813f789b81b2761c88073b7 (atomic ledger/results publication)
**Ledger generation:** 4687 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.3 | 102.004 | 85.840 | +4.52% | +0.23% | 5.53x | 1.7 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 179.4438 | 94.859 | 96.417 | +9.27% | +0.22% | 0.73x | 7.2 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03826 | 94.649 | 92.909 | +6.63% | -0.16% | 1.25x | 2.6 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.177e-06 | 89.253 | 91.090 | +5.51% | +0.55% | 0.54x | 2.4 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47294.5 | 84.023 | 79.411 | +3.49% | +0.15% | 1.38x | 0.0 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79391 | 80.692 | 76.626 | +3.10% | +0.13% | 1.34x | 0.1 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2555 | 78.972 | 77.994 | +8.91% | +0.04% | 1.08x | 15.6 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 43.25 | 78.926 | 78.473 | +3.52% | +0.30% | 0.89x | 2.3 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1563.58 | 76.231 | 77.605 | +3.23% | +0.22% | 0.75x | 0.1 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.05004 | 75.251 | 79.781 | +4.49% | +0.25% | 0.42x | 0.3 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.120213 | 70.136 | 67.535 | +1.84% | -0.06% | 1.29x | 0.7 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | VVV/USD | 28.353 | 60.939 | 56.816 | +0.59% | +0.84% | 0.99x | 0.7 | 2026-12-19T14:01:49.579954+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.417 | 179.4438 | +0.22% | 0.73x |
| 2 | NIGHT/USD | 92.909 | 0.03826 | -0.16% | 1.25x |
| 3 | PEPE/USD | 91.090 | 4.177e-06 | +0.55% | 0.54x |
| 4 | SOL/USD | 85.840 | 60.3 | +0.23% | 5.53x |
| 5 | XDG/USD | 79.781 | 0.05004 | +0.25% | 0.42x |
| 6 | XBT/USD | 79.411 | 47294.5 | +0.15% | 1.38x |
| 7 | LTC/USD | 78.473 | 43.25 | +0.30% | 0.89x |
| 8 | WLD/USD | 77.994 | 0.2555 | +0.04% | 1.08x |
| 9 | ETH/USD | 77.605 | 1563.58 | +0.22% | 0.75x |
| 10 | XRP/USD | 76.626 | 0.79391 | +0.13% | 1.34x |
| 11 | XLM/USD | 67.535 | 0.120213 | -0.06% | 1.29x |
| 12 | VVV/USD | 56.816 | 28.353 | +0.84% | 0.99x |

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

- Persisted scans: 4687; predictions: 46108; observations: 2832300.
- Matured sampled outcomes across 1/6/24/48h: 136162; gap abstentions: 44323. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50495604645 · **Generation:** 4687 · **Legacy run:** 50495604645
**Main quote time:** 2026-12-19T14:01:56.490885+00:00 · **Legacy report time:** 2026-12-19T14:02:28.325375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.3 | 102.00 | +0.23% | 5.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 179.4438 | 94.86 | +0.22% | 0.73x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.03826 | 94.65 | -0.16% | 1.25x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 4.177e-06 | 89.25 | +0.55% | 0.54x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD ⭐ | 47294.5 | 84.02 | +0.15% | 1.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79391 | 80.69 | +0.13% | 1.34x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | WLD/USD | 0.2555 | 78.97 | +0.04% | 1.08x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 43.25 | 78.93 | +0.30% | 0.89x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1563.58 | 76.23 | +0.22% | 0.75x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.05004 | 75.25 | +0.25% | 0.42x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.120213 | 70.14 | -0.06% | 1.29x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | VVV/USD | 28.353 | 60.94 | +0.84% | 0.99x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.32 | 100.00 | +0.23% | 5.53x | 41642 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47305.1 | 96.10 | +0.15% | 1.38x | 165107 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.79441 | 90.71 | +0.13% | 1.34x | 43393 | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.04635 | 80.28 | +0.22% | 1.78x | 5314 | STRONG 80/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** SOL/USD, XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
