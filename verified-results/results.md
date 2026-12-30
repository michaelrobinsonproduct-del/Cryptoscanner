# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T04:20:03.561426+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52677320149
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f224deeb438804967049a188cb58fe823392c3b4 (atomic ledger/results publication)
**Ledger generation:** 5894 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06259 | 89.970 | 83.604 | +6.66% | -0.60% | 1.94x | 16.0 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 36.37 | 80.068 | 65.492 | +2.01% | -0.08% | 2.54x | 7.1 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.0927 | 73.046 | 75.460 | +3.48% | +0.55% | 0.48x | 2.2 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003429 | 72.487 | 73.946 | +4.64% | +0.06% | 0.82x | 5.8 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 871.71 | 71.412 | 58.265 | +0.79% | -0.37% | 4.56x | 4.6 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.5277 | 61.583 | 46.251 | +0.32% | +0.07% | 4.53x | 4.2 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1540.88 | 59.979 | 57.105 | +0.31% | +0.06% | 1.26x | 0.1 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04188 | 58.704 | 56.237 | +2.62% | -0.43% | 1.46x | 14.3 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.11408 | 56.860 | 53.323 | +0.39% | +0.33% | 1.19x | 8.8 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BASED/USD | 0.06258 | 53.818 | 51.914 | +3.90% | -1.27% | 1.83x | 16.0 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AKT/USD | 0.3512 | 39.284 | 26.944 | +0.43% | +0.66% | 1.90x | 14.2 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ENSO/USD | 0.32 | 33.992 | 33.135 | +1.46% | +0.41% | 0.88x | 15.6 | 2026-12-30T04:19:55.537273+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.604 | 0.06259 | -0.60% | 1.94x |
| 2 | CC/USD | 75.460 | 0.0927 | +0.55% | 0.48x |
| 3 | PENGU/USD | 73.946 | 0.003429 | +0.06% | 0.82x |
| 4 | VVV/USD | 65.492 | 36.37 | -0.08% | 2.54x |
| 5 | ZEC/USD | 58.265 | 871.71 | -0.37% | 4.56x |
| 6 | ETH/USD | 57.105 | 1540.88 | +0.06% | 1.26x |
| 7 | NIGHT/USD | 56.237 | 0.04188 | -0.43% | 1.46x |
| 8 | ALGO/USD | 53.323 | 0.11408 | +0.33% | 1.19x |
| 9 | BASED/USD | 51.914 | 0.06258 | -1.27% | 1.83x |
| 10 | UNI/USD | 46.251 | 4.5277 | +0.07% | 4.53x |
| 11 | ENSO/USD | 33.135 | 0.32 | +0.41% | 0.88x |
| 12 | AKT/USD | 26.944 | 0.3512 | +0.66% | 1.90x |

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

- Persisted scans: 5894; predictions: 56758; observations: 3559448.
- Matured sampled outcomes across 1/6/24/48h: 172955; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1160 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52677320149 · **Generation:** 5894 · **Legacy run:** 52677320149
**Main quote time:** 2026-12-30T04:20:03.561426+00:00 · **Legacy report time:** 2026-12-30T04:20:38.798913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06259 | 89.97 | -0.60% | 1.94x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 36.37 | 80.07 | -0.08% | 2.54x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.0927 | 73.05 | +0.55% | 0.48x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | PENGU/USD | 0.003429 | 72.49 | +0.06% | 0.82x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 871.71 | 71.41 | -0.37% | 4.56x | STRONG 76/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD ⭐ | 4.5277 | 61.58 | +0.07% | 4.53x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1540.88 | 59.98 | +0.06% | 1.26x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | NIGHT/USD | 0.04188 | 58.70 | -0.43% | 1.46x | WEAK 44/100 | HIGH 67/100 | Watch |
| 9 | ALGO/USD | 0.11408 | 56.86 | +0.33% | 1.19x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | BASED/USD | 0.06258 | 53.82 | -1.27% | 1.83x | WEAK 42/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AKT/USD | 0.3512 | 39.28 | +0.66% | 1.90x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 12 | ENSO/USD | 0.32 | 33.99 | +0.41% | 0.88x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06262 | 84.64 | +0.24% | 1.99x | 10796 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 874.97 | 67.20 | +0.38% | 7.57x | 49106 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1543.05 | 58.65 | +0.52% | 1.45x | 37110 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 4.5277 | 47.18 | +0.49% | 5.92x | 5142 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ZEC/USD, UNI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
