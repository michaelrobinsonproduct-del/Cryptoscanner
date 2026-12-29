# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:17:47.877130+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52479703317
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ede0d75becfa986eb9744a37d929c003356e9e20 (atomic ledger/results publication)
**Ledger generation:** 5776 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.131 | 97.666 | 77.784 | +3.85% | +1.43% | 2.27x | 8.4 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZAMA/USD | 0.02988 | 58.956 | 50.174 | +3.25% | +0.44% | 1.66x | 6.7 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10733 | 56.544 | 44.934 | +0.68% | +0.96% | 1.68x | 12.1 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6526 | 56.451 | 41.084 | +0.34% | +0.43% | 2.32x | 6.0 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00040861 | 52.056 | 55.749 | +9.90% | +0.11% | 0.58x | 42.7 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | WEAK 31/100 | EXTREME 97/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2182 | 51.020 | 55.876 | +0.54% | +0.33% | 0.35x | 5.9 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003211 | 42.164 | 38.681 | +1.26% | +0.03% | 1.33x | 6.2 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04564 | 34.758 | 40.799 | +0.44% | +0.22% | 0.29x | 4.4 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | KMNO/USD | 0.01933 | 32.934 | 55.362 | +10.02% | -3.36% | 0.44x | 41.5 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | WEAK 6/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.285238 | 31.732 | 39.510 | +0.33% | -0.16% | 0.30x | 0.7 | 2026-12-29T08:17:41.105409+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.784 | 38.131 | +1.43% | 2.27x |
| 2 | NEAR/USD | 55.876 | 2.2182 | +0.33% | 0.35x |
| 3 | AKE/USD | 55.749 | 0.00040861 | +0.11% | 0.58x |
| 4 | KMNO/USD | 55.362 | 0.01933 | -3.36% | 0.44x |
| 5 | ZAMA/USD | 50.174 | 0.02988 | +0.44% | 1.66x |
| 6 | ALGO/USD | 44.934 | 0.10733 | +0.96% | 1.68x |
| 7 | UNI/USD | 41.084 | 4.6526 | +0.43% | 2.32x |
| 8 | HBAR/USD | 40.799 | 0.04564 | +0.22% | 0.29x |
| 9 | TRX/USD | 39.510 | 0.285238 | -0.16% | 0.30x |
| 10 | PENGU/USD | 38.681 | 0.003211 | +0.03% | 1.33x |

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

- Persisted scans: 5776; predictions: 55405; observations: 3488100.
- Matured sampled outcomes across 1/6/24/48h: 168713; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1143 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52479703317 · **Generation:** 5776 · **Legacy run:** 52479703317
**Main quote time:** 2026-12-29T08:17:47.877130+00:00 · **Legacy report time:** 2026-12-29T08:18:21.708085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.131 | 97.67 | +1.43% | 2.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZAMA/USD ⭐ | 0.02988 | 58.96 | +0.44% | 1.66x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD | 0.10733 | 56.54 | +0.96% | 1.68x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD | 4.6526 | 56.45 | +0.43% | 2.32x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | AKE/USD | 0.00040861 | 52.06 | +0.11% | 0.58x | WEAK 31/100 | EXTREME 97/100 | Do nothing |
| 6 | NEAR/USD | 2.2182 | 51.02 | +0.33% | 0.35x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | PENGU/USD | 0.003211 | 42.16 | +0.03% | 1.33x | MODERATE 56/100 | HIGH 60/100 | Watch |
| 8 | HBAR/USD | 0.04564 | 34.76 | +0.22% | 0.29x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | KMNO/USD | 0.01933 | 32.93 | -3.36% | 0.44x | WEAK 6/100 | EXTREME 100/100 | Do nothing |
| 10 | TRX/USD | 0.285238 | 31.73 | -0.16% | 0.30x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.212 | 94.38 | +1.43% | 2.27x | 15152 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZAMA/USD ⭐ | 0.02988 | 55.44 | +0.44% | 1.66x | 1253 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | AUD/USD | 0.65185 | 53.24 | +0.09% | 4.27x | 4250 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
