# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T09:37:56.114098+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52492296499
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63e26cdb3ed044041e1a3a941f8a24c90a8a7b37 (atomic ledger/results publication)
**Ledger generation:** 5784 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3163 | 87.616 | 70.764 | +7.48% | +0.93% | 2.22x | 12.7 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 38.068 | 76.883 | 74.995 | +3.68% | +0.03% | 1.18x | 11.6 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00040358 | 76.711 | 62.935 | +8.55% | -0.24% | 3.09x | 28.3 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.03011 | 61.215 | 56.155 | +4.04% | -0.50% | 1.75x | 6.6 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.227 | 58.568 | 60.027 | +0.94% | +0.14% | 0.78x | 3.1 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.09036 | 55.484 | 54.257 | +2.10% | +0.37% | 0.94x | 6.6 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 39.98 | 54.499 | 56.561 | +0.40% | +0.15% | 0.72x | 2.5 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10924 | 54.238 | 58.092 | +2.47% | -0.37% | 0.80x | 8.2 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | KMNO/USD | 0.01898 | 52.262 | 57.860 | +8.03% | +0.05% | 0.41x | 36.9 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.6799 | 51.392 | 47.128 | +0.93% | +0.16% | 1.34x | 3.4 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286321 | 46.601 | 42.542 | +0.71% | -0.04% | 1.42x | 0.0 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5582 | 45.687 | 53.133 | +0.40% | +0.14% | 0.18x | 3.6 | 2026-12-29T09:37:50.142857+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.995 | 38.068 | +0.03% | 1.18x |
| 2 | GRASS/USD | 70.764 | 0.3163 | +0.93% | 2.22x |
| 3 | AKE/USD | 62.935 | 0.00040358 | -0.24% | 3.09x |
| 4 | NEAR/USD | 60.027 | 2.227 | +0.14% | 0.78x |
| 5 | ALGO/USD | 58.092 | 0.10924 | -0.37% | 0.80x |
| 6 | KMNO/USD | 57.860 | 0.01898 | +0.05% | 0.41x |
| 7 | LTC/USD | 56.561 | 39.98 | +0.15% | 0.72x |
| 8 | ZAMA/USD | 56.155 | 0.03011 | -0.50% | 1.75x |
| 9 | CC/USD | 54.257 | 0.09036 | +0.37% | 0.94x |
| 10 | SUI/USD | 53.133 | 0.5582 | +0.14% | 0.18x |
| 11 | UNI/USD | 47.128 | 4.6799 | +0.16% | 1.34x |
| 12 | TRX/USD | 42.542 | 0.286321 | -0.04% | 1.42x |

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

- Persisted scans: 5784; predictions: 55500; observations: 3492940.
- Matured sampled outcomes across 1/6/24/48h: 168967; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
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

**Writer:** 52492296499 · **Generation:** 5784 · **Legacy run:** 52492296499
**Main quote time:** 2026-12-29T09:37:56.114098+00:00 · **Legacy report time:** 2026-12-29T09:38:25.883402+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3163 | 87.62 | +0.93% | 2.22x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 38.068 | 76.88 | +0.03% | 1.18x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | AKE/USD | 0.00040358 | 76.71 | -0.24% | 3.09x | MODERATE 58/100 | VERY_HIGH 78/100 | Watch |
| 4 | ZAMA/USD | 0.03011 | 61.21 | -0.50% | 1.75x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 5 | NEAR/USD | 2.227 | 58.57 | +0.14% | 0.78x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.09036 | 55.48 | +0.37% | 0.94x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 39.98 | 54.50 | +0.15% | 0.72x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.10924 | 54.24 | -0.37% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | KMNO/USD | 0.01898 | 52.26 | +0.05% | 0.41x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 10 | UNI/USD | 4.6799 | 51.39 | +0.16% | 1.34x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 11 | TRX/USD | 0.286321 | 46.60 | -0.04% | 1.42x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5582 | 45.69 | +0.14% | 0.18x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3163 | 66.38 | +0.93% | 2.22x | 1134 | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 2 | GBP/USD | 1.27969 | 61.63 | +0.07% | 9.56x | 19054 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
