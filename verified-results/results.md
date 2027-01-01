# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T06:16:39.764575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53098696322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0574e5d49a0c704832b78db570d66be638a5596c (atomic ledger/results publication)
**Ledger generation:** 6124 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04254 | 83.542 | 82.296 | +4.86% | +1.12% | 0.57x | 2.4 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5463 | 80.653 | 66.576 | +1.96% | +0.46% | 2.18x | 4.3 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00915 | 77.901 | 72.308 | +5.66% | +1.33% | 0.90x | 10.9 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.19 | 71.389 | 56.389 | +0.30% | +0.00% | 2.65x | 1.4 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04366 | 66.345 | 51.231 | +3.34% | +0.02% | 4.29x | 6.9 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XMR/USD | 399.26 | 65.698 | 50.986 | +0.92% | -0.06% | 4.04x | 3.5 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 35.486 | 65.587 | 67.448 | +2.15% | +0.48% | 0.57x | 4.5 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DRIFT/USD | 0.006516 | 61.581 | 75.449 | +8.95% | -1.62% | 0.42x | 1.5 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | WEAK 36/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.74118 | 58.200 | 57.216 | +0.33% | +0.20% | 1.00x | 0.1 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 59.88 | 51.728 | 55.923 | +0.25% | +0.12% | 0.52x | 1.7 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.13799 | 51.627 | 52.959 | +2.72% | +0.60% | 0.56x | 8.0 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CRV/USD | 0.1262 | 51.229 | 34.918 | +0.32% | +0.26% | 3.77x | 9.5 | 2027-01-01T06:16:33.575634+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 82.296 | 0.04254 | +1.12% | 0.57x |
| 2 | DRIFT/USD | 75.449 | 0.006516 | -1.62% | 0.42x |
| 3 | MON/USD | 72.308 | 0.00915 | +1.33% | 0.90x |
| 4 | VVV/USD | 67.448 | 35.486 | +0.48% | 0.57x |
| 5 | NEAR/USD | 66.576 | 2.5463 | +0.46% | 2.18x |
| 6 | XRP/USD | 57.216 | 0.74118 | +0.20% | 1.00x |
| 7 | HYPE/USD | 56.389 | 70.19 | +0.00% | 2.65x |
| 8 | SOL/USD | 55.923 | 59.88 | +0.12% | 0.52x |
| 9 | ONDO/USD | 52.959 | 0.13799 | +0.60% | 0.56x |
| 10 | SKY/USD | 51.231 | 0.04366 | +0.02% | 4.29x |
| 11 | XMR/USD | 50.986 | 399.26 | -0.06% | 4.04x |
| 12 | CRV/USD | 34.918 | 0.1262 | +0.26% | 3.77x |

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

- Persisted scans: 6124; predictions: 59379; observations: 3698587.
- Matured sampled outcomes across 1/6/24/48h: 184121; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1384 (sampled only; not a success-rate estimate).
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

**Writer:** 53098696322 · **Generation:** 6124 · **Legacy run:** 53098696322
**Main quote time:** 2027-01-01T06:16:39.764575+00:00 · **Legacy report time:** 2027-01-01T06:17:22.277988+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04254 | 83.54 | +1.12% | 0.57x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5463 | 80.65 | +0.46% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00915 | 77.90 | +1.33% | 0.90x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 4 | HYPE/USD | 70.19 | 71.39 | +0.00% | 2.65x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | SKY/USD | 0.04366 | 66.35 | +0.02% | 4.29x | STRONG 78/100 | HIGH 67/100 | Watch |
| 6 | XMR/USD | 399.26 | 65.70 | -0.06% | 4.04x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 35.486 | 65.59 | +0.48% | 0.57x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | DRIFT/USD | 0.006516 | 61.58 | -1.62% | 0.42x | WEAK 36/100 | EXTREME 92/100 | Do nothing |
| 9 | XRP/USD | 0.74118 | 58.20 | +0.20% | 1.00x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 59.88 | 51.73 | +0.12% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | ONDO/USD | 0.13799 | 51.63 | +0.60% | 0.56x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | CRV/USD | 0.1262 | 51.23 | +0.26% | 3.77x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5496 | 73.03 | +0.46% | 2.18x | 19978 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
