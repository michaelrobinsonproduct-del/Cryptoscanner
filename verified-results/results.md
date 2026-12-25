# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T18:43:08.838530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51830036455
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7cad674c63551fa3713cd2ccdbc6804cf365beb0 (atomic ledger/results publication)
**Ledger generation:** 5401 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 397.55 | 88.916 | 77.511 | +3.49% | +0.20% | 2.04x | 3.8 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08751 | 87.122 | 76.886 | +6.07% | +1.22% | 1.41x | 9.1 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70889 | 82.207 | 83.036 | +7.70% | -0.25% | 1.04x | 11.7 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103184 | 79.403 | 65.046 | +7.65% | +1.10% | 1.88x | 35.9 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ETH/USD | 1575.78 | 68.713 | 61.863 | +0.98% | -0.08% | 1.72x | 0.1 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03794 | 67.835 | 68.256 | +4.49% | +0.16% | 0.88x | 2.6 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 49425.5 | 64.061 | 58.441 | +0.49% | -0.15% | 1.63x | 0.0 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.71 | 54.643 | 38.744 | +0.40% | +0.18% | 8.98x | 5.3 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81351 | 53.810 | 57.467 | +0.38% | -0.15% | 0.71x | 0.4 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 465.66 | 36.211 | 38.044 | +0.49% | -0.12% | 0.88x | 1.3 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4531 | 34.413 | 36.919 | +0.53% | -0.06% | 0.78x | 6.2 | 2026-12-25T18:43:00.958516+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 83.036 | 0.70889 | -0.25% | 1.04x |
| 2 | XMR/USD | 77.511 | 397.55 | +0.20% | 2.04x |
| 3 | CC/USD | 76.886 | 0.08751 | +1.22% | 1.41x |
| 4 | NIGHT/USD | 68.256 | 0.03794 | +0.16% | 0.88x |
| 5 | CAP/USD | 65.046 | 0.103184 | +1.10% | 1.88x |
| 6 | ETH/USD | 61.863 | 1575.78 | -0.08% | 1.72x |
| 7 | XBT/USD | 58.441 | 49425.5 | -0.15% | 1.63x |
| 8 | XRP/USD | 57.467 | 0.81351 | -0.15% | 0.71x |
| 9 | AAVE/USD | 38.744 | 94.71 | +0.18% | 8.98x |
| 10 | BNB/USD | 38.044 | 465.66 | -0.12% | 0.88x |
| 11 | PEARL/USD | 36.919 | 1.4531 | -0.06% | 0.78x |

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

- Persisted scans: 5401; predictions: 52489; observations: 3261613.
- Matured sampled outcomes across 1/6/24/48h: 156534; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51830036455 · **Generation:** 5401 · **Legacy run:** 51830036455
**Main quote time:** 2026-12-25T18:43:08.838530+00:00 · **Legacy report time:** 2026-12-25T18:43:33.378896+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 397.55 | 88.92 | +0.20% | 2.04x | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.08751 | 87.12 | +1.22% | 1.41x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.70889 | 82.21 | -0.25% | 1.04x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 4 | CAP/USD ⭐ | 0.103184 | 79.40 | +1.10% | 1.88x | STRONG 80/100 | HIGH 67/100 | Consider small entry |
| 5 | ETH/USD | 1575.78 | 68.71 | -0.08% | 1.72x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.03794 | 67.83 | +0.16% | 0.88x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 49425.5 | 64.06 | -0.15% | 1.63x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | AAVE/USD | 94.71 | 54.64 | +0.18% | 8.98x | STRONG 72/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.81351 | 53.81 | -0.15% | 0.71x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 465.66 | 36.21 | -0.12% | 0.88x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | PEARL/USD | 1.4531 | 34.41 | -0.06% | 0.78x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08758 | 91.12 | +1.22% | 1.41x | 8244 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.103252 | 88.29 | +1.10% | 1.88x | 9413 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 397.55 | 85.00 | +0.20% | 2.04x | 10795 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, CC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
