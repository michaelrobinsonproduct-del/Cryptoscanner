# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T09:21:43.552167+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52937792691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22a2a8d82864a0b83bf1e04dbe0561ff1399d651 (atomic ledger/results publication)
**Ledger generation:** 6037 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07908 | 111.948 | 96.205 | +7.46% | +0.91% | 2.12x | 7.6 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1038.93 | 95.827 | 96.292 | +6.73% | -0.50% | 1.21x | 7.4 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CC/USD | 0.10316 | 89.821 | 94.021 | +5.99% | -0.06% | 0.61x | 5.8 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.32 | 82.711 | 87.602 | +4.76% | +0.07% | 0.47x | 1.4 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ETH/USD | 1630.16 | 75.461 | 69.922 | +2.23% | -0.22% | 1.66x | 1.4 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ATOM/USD | 1.0091 | 75.333 | 70.722 | +10.19% | +0.11% | 1.41x | 12.9 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 7 | LTC/USD | 41.52 | 75.114 | 76.295 | +3.39% | +0.10% | 0.83x | 4.8 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04356 | 73.693 | 58.463 | +1.30% | +0.05% | 3.24x | 2.3 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 50739.5 | 68.260 | 66.090 | +1.59% | -0.22% | 1.33x | 0.0 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | UNI/USD | 4.9278 | 67.652 | 52.003 | +0.32% | +0.13% | 3.02x | 5.3 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.622 | 65.100 | 72.728 | +2.86% | -0.20% | 0.34x | 4.6 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | DASH/USD | 35.463 | 61.442 | 74.694 | +3.65% | -0.92% | 0.13x | 8.7 | 2026-12-31T09:21:35.183028+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.292 | 1038.93 | -0.50% | 1.21x |
| 2 | STRK/USD | 96.205 | 0.07908 | +0.91% | 2.12x |
| 3 | CC/USD | 94.021 | 0.10316 | -0.06% | 0.61x |
| 4 | HYPE/USD | 87.602 | 69.32 | +0.07% | 0.47x |
| 5 | LTC/USD | 76.295 | 41.52 | +0.10% | 0.83x |
| 6 | DASH/USD | 74.694 | 35.463 | -0.92% | 0.13x |
| 7 | NEAR/USD | 72.728 | 2.622 | -0.20% | 0.34x |
| 8 | ATOM/USD | 70.722 | 1.0091 | +0.11% | 1.41x |
| 9 | ETH/USD | 69.922 | 1630.16 | -0.22% | 1.66x |
| 10 | XBT/USD | 66.090 | 50739.5 | -0.22% | 1.33x |
| 11 | NIGHT/USD | 58.463 | 0.04356 | +0.05% | 3.24x |
| 12 | UNI/USD | 52.003 | 4.9278 | +0.13% | 3.02x |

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

- Persisted scans: 6037; predictions: 58464; observations: 3645927.
- Matured sampled outcomes across 1/6/24/48h: 179537; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1232 (sampled only; not a success-rate estimate).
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

**Writer:** 52937792691 · **Generation:** 6037 · **Legacy run:** 52937792691
**Main quote time:** 2026-12-31T09:21:43.552167+00:00 · **Legacy report time:** 2026-12-31T09:22:21.508941+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07908 | 111.95 | +0.91% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 1038.93 | 95.83 | -0.50% | 1.21x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | CC/USD | 0.10316 | 89.82 | -0.06% | 0.61x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD | 69.32 | 82.71 | +0.07% | 0.47x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | ETH/USD | 1630.16 | 75.46 | -0.22% | 1.66x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | ATOM/USD ⭐ | 1.0091 | 75.33 | +0.11% | 1.41x | STRONG 78/100 | HIGH 66/100 | Watch |
| 7 | LTC/USD | 41.52 | 75.11 | +0.10% | 0.83x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04356 | 73.69 | +0.05% | 3.24x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD | 50739.5 | 68.26 | -0.22% | 1.33x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | UNI/USD | 4.9278 | 67.65 | +0.13% | 3.02x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.622 | 65.10 | -0.20% | 0.34x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | DASH/USD | 35.463 | 61.44 | -0.92% | 0.13x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0794 | 92.20 | +0.91% | 2.12x | 21645 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ATOM/USD ⭐ | 1.0124 | 69.79 | +0.11% | 1.41x | 2224 | STRONG 75/100 | HIGH 66/100 | Watch |

**Same-run overlap:** STRK/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
