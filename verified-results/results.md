# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T23:26:21.749599+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52860824920
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 65d8b608254e19c5e53e07fb08cc8841bb0a4d28 (atomic ledger/results publication)
**Ledger generation:** 5993 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003527 | 100.541 | 86.813 | +7.63% | -0.25% | 5.97x | 8.5 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 4.8681 | 99.597 | 94.339 | +7.87% | -0.34% | 1.70x | 6.0 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.0968 | 94.917 | 97.933 | +8.06% | -0.46% | 0.93x | 4.1 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2573 | 94.723 | 77.380 | +7.25% | +0.47% | 3.80x | 7.8 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04284 | 92.042 | 87.486 | +4.97% | +0.80% | 1.05x | 4.7 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11741 | 89.389 | 73.964 | +3.32% | +0.09% | 2.75x | 8.5 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1269 | 80.683 | 82.315 | +8.65% | +0.55% | 0.56x | 7.9 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AAVE/USD | 95.8 | 78.370 | 81.529 | +5.76% | +0.25% | 0.56x | 5.2 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.394 | 77.424 | 83.627 | +8.87% | -0.25% | 0.50x | 8.4 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 49729.2 | 72.814 | 79.860 | +3.55% | -0.04% | 0.31x | 0.0 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1581.23 | 67.724 | 74.891 | +2.93% | -0.04% | 0.30x | 1.3 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0465911 | 62.984 | 48.019 | +0.82% | -0.01% | 3.52x | 0.4 | 2026-12-30T23:26:14.136763+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.933 | 0.0968 | -0.46% | 0.93x |
| 2 | UNI/USD | 94.339 | 4.8681 | -0.34% | 1.70x |
| 3 | NIGHT/USD | 87.486 | 0.04284 | +0.80% | 1.05x |
| 4 | PENGU/USD | 86.813 | 0.003527 | -0.25% | 5.97x |
| 5 | LIGHTER/USD | 83.627 | 2.394 | -0.25% | 0.50x |
| 6 | ENA/USD | 82.315 | 0.1269 | +0.55% | 0.56x |
| 7 | AAVE/USD | 81.529 | 95.8 | +0.25% | 0.56x |
| 8 | XBT/USD | 79.860 | 49729.2 | -0.04% | 0.31x |
| 9 | WLD/USD | 77.380 | 0.2573 | +0.47% | 3.80x |
| 10 | ETH/USD | 74.891 | 1581.23 | -0.04% | 0.30x |
| 11 | ALGO/USD | 73.964 | 0.11741 | +0.09% | 2.75x |
| 12 | XDG/USD | 48.019 | 0.0465911 | -0.01% | 3.52x |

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

- Persisted scans: 5993; predictions: 57942; observations: 3619292.
- Matured sampled outcomes across 1/6/24/48h: 177208; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52860824920 · **Generation:** 5993 · **Legacy run:** 52860824920
**Main quote time:** 2026-12-30T23:26:21.749599+00:00 · **Legacy report time:** 2026-12-30T23:26:59.537313+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD | 0.003527 | 100.54 | -0.25% | 5.97x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 4.8681 | 99.60 | -0.34% | 1.70x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.0968 | 94.92 | -0.46% | 0.93x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | WLD/USD ⭐ | 0.2573 | 94.72 | +0.47% | 3.80x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.04284 | 92.04 | +0.80% | 1.05x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD ⭐ | 0.11741 | 89.39 | +0.09% | 2.75x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD | 0.1269 | 80.68 | +0.55% | 0.56x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 8 | AAVE/USD | 95.8 | 78.37 | +0.25% | 0.56x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.394 | 77.42 | -0.25% | 0.50x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 49729.2 | 72.81 | -0.04% | 0.31x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1581.23 | 67.72 | -0.04% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0465911 | 62.98 | -0.01% | 3.52x | MODERATE 61/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04286 | 97.96 | +0.80% | 1.05x | 29314 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.1174 | 85.34 | +0.09% | 2.75x | 12302 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2571 | 83.17 | +0.47% | 3.80x | 3208 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** WLD/USD, NIGHT/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
