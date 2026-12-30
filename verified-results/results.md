# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T18:38:39.467408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52813361935
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed18eac687055a211aa6ee3e3f7d5ed8dac2dfc4 (atomic ledger/results publication)
**Ledger generation:** 5971 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 947.37 | 104.680 | 99.103 | +9.54% | +0.54% | 1.29x | 1.8 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.441 | 97.612 | 97.543 | +7.08% | +0.58% | 0.71x | 4.9 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11898 | 94.239 | 84.531 | +4.70% | +1.29% | 1.33x | 6.7 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 4 | UNI/USD | 4.7376 | 94.155 | 87.182 | +4.97% | +0.61% | 1.39x | 5.3 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CC/USD | 0.0955 | 92.381 | 97.380 | +6.61% | +0.08% | 0.46x | 5.2 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003485 | 90.251 | 87.832 | +6.35% | +0.75% | 0.87x | 5.8 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.306 | 76.823 | 70.776 | +4.87% | +1.14% | 1.04x | 13.0 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1562.55 | 74.362 | 66.755 | +1.72% | +0.45% | 1.54x | 0.5 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ENA/USD | 0.1224 | 68.195 | 68.454 | +4.79% | +0.33% | 0.81x | 8.2 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04203 | 67.620 | 73.545 | +2.99% | -0.14% | 0.48x | 4.8 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.823e-06 | 64.152 | 47.445 | +1.46% | +0.34% | 3.63x | 2.6 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 48425 | 60.919 | 60.849 | +0.84% | +0.10% | 0.96x | 0.0 | 2026-12-30T18:38:30.939599+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.103 | 947.37 | +0.54% | 1.29x |
| 2 | NEAR/USD | 97.543 | 2.441 | +0.58% | 0.71x |
| 3 | CC/USD | 97.380 | 0.0955 | +0.08% | 0.46x |
| 4 | PENGU/USD | 87.832 | 0.003485 | +0.75% | 0.87x |
| 5 | UNI/USD | 87.182 | 4.7376 | +0.61% | 1.39x |
| 6 | ALGO/USD | 84.531 | 0.11898 | +1.29% | 1.33x |
| 7 | NIGHT/USD | 73.545 | 0.04203 | -0.14% | 0.48x |
| 8 | LIGHTER/USD | 70.776 | 2.306 | +1.14% | 1.04x |
| 9 | ENA/USD | 68.454 | 0.1224 | +0.33% | 0.81x |
| 10 | ETH/USD | 66.755 | 1562.55 | +0.45% | 1.54x |
| 11 | XBT/USD | 60.849 | 48425 | +0.10% | 0.96x |
| 12 | PEPE/USD | 47.445 | 3.823e-06 | +0.34% | 3.63x |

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

- Persisted scans: 5971; predictions: 57682; observations: 3605978.
- Matured sampled outcomes across 1/6/24/48h: 176126; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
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

**Writer:** 52813361935 · **Generation:** 5971 · **Legacy run:** 52813361935
**Main quote time:** 2026-12-30T18:38:39.467408+00:00 · **Legacy report time:** 2026-12-30T18:39:17.669704+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.37 | 104.68 | +0.54% | 1.29x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.441 | 97.61 | +0.58% | 0.71x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.11898 | 94.24 | +1.29% | 1.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 4.7376 | 94.16 | +0.61% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | CC/USD | 0.0955 | 92.38 | +0.08% | 0.46x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD | 0.003485 | 90.25 | +0.75% | 0.87x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | LIGHTER/USD ⭐ | 2.306 | 76.82 | +1.14% | 1.04x | STRONG 78/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD ⭐ | 1562.55 | 74.36 | +0.45% | 1.54x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | ENA/USD | 0.1224 | 68.20 | +0.33% | 0.81x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | NIGHT/USD | 0.04203 | 67.62 | -0.14% | 0.48x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | PEPE/USD | 3.823e-06 | 64.15 | +0.34% | 3.63x | STRONG 87/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 48425 | 60.92 | +0.10% | 0.96x | MODERATE 50/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.57 | 100.00 | +0.54% | 1.29x | 50287 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 4.7398 | 96.64 | +0.61% | 1.39x | 7075 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.11897 | 90.17 | +1.29% | 1.33x | 12555 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.306 | 81.48 | +1.14% | 1.04x | 6332 | STRONG 86/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1561.96 | 75.49 | +0.45% | 1.54x | 40239 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, ALGO/USD, UNI/USD, LIGHTER/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
