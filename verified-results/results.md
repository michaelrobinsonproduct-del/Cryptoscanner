# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T17:40:47.556829+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52803683789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c9c51e2165267f0f48628c6a9ecb72e2f5397ce3 (atomic ledger/results publication)
**Ledger generation:** 5967 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09521 | 117.333 | 97.944 | +6.28% | +0.88% | 5.75x | 2.1 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.4388 | 110.958 | 97.742 | +6.99% | -0.25% | 2.45x | 4.5 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.12078 | 107.529 | 91.531 | +6.28% | +0.20% | 9.64x | 14.9 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 948.25 | 96.639 | 98.470 | +9.64% | +0.07% | 0.78x | 3.1 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04231 | 96.445 | 79.546 | +3.68% | +0.38% | 8.76x | 2.4 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | UNI/USD | 4.7396 | 92.402 | 87.914 | +5.02% | -0.01% | 1.45x | 4.4 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003482 | 85.771 | 85.916 | +6.26% | -0.83% | 1.40x | 8.6 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1564.53 | 71.819 | 67.882 | +1.84% | +0.08% | 1.35x | 0.1 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1235 | 69.772 | 75.628 | +5.74% | -0.48% | 0.66x | 8.1 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.42652 | 66.477 | 53.223 | +0.32% | +0.18% | 2.23x | 4.6 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BCH/USD | 182.65 | 63.942 | 48.449 | +2.12% | +0.10% | 3.47x | 3.3 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.299 | 63.410 | 72.561 | +4.55% | -0.17% | 0.17x | 8.7 | 2026-12-30T17:40:39.493359+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.470 | 948.25 | +0.07% | 0.78x |
| 2 | CC/USD | 97.944 | 0.09521 | +0.88% | 5.75x |
| 3 | NEAR/USD | 97.742 | 2.4388 | -0.25% | 2.45x |
| 4 | ALGO/USD | 91.531 | 0.12078 | +0.20% | 9.64x |
| 5 | UNI/USD | 87.914 | 4.7396 | -0.01% | 1.45x |
| 6 | PENGU/USD | 85.916 | 0.003482 | -0.83% | 1.40x |
| 7 | NIGHT/USD | 79.546 | 0.04231 | +0.38% | 8.76x |
| 8 | ENA/USD | 75.628 | 0.1235 | -0.48% | 0.66x |
| 9 | LIGHTER/USD | 72.561 | 2.299 | -0.17% | 0.17x |
| 10 | ETH/USD | 67.882 | 1564.53 | +0.08% | 1.35x |
| 11 | LINK/USD | 53.223 | 7.42652 | +0.18% | 2.23x |
| 12 | BCH/USD | 48.449 | 182.65 | +0.10% | 3.47x |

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

- Persisted scans: 5967; predictions: 57634; observations: 3603560.
- Matured sampled outcomes across 1/6/24/48h: 175925; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52803683789 · **Generation:** 5967 · **Legacy run:** 52803683789
**Main quote time:** 2026-12-30T17:40:47.556829+00:00 · **Legacy report time:** 2026-12-30T17:41:32.392692+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09521 | 117.33 | +0.88% | 5.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.4388 | 110.96 | -0.25% | 2.45x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.12078 | 107.53 | +0.20% | 9.64x | STRONG 100/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 948.25 | 96.64 | +0.07% | 0.78x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04231 | 96.44 | +0.38% | 8.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD | 4.7396 | 92.40 | -0.01% | 1.45x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | PENGU/USD | 0.003482 | 85.77 | -0.83% | 1.40x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD ⭐ | 1564.53 | 71.82 | +0.08% | 1.35x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | ENA/USD | 0.1235 | 69.77 | -0.48% | 0.66x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.42652 | 66.48 | +0.18% | 2.23x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | BCH/USD | 182.65 | 63.94 | +0.10% | 3.47x | STRONG 77/100 | HIGH 60/100 | Watch |
| 12 | LIGHTER/USD | 2.299 | 63.41 | -0.17% | 0.17x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09523 | 100.00 | +0.88% | 5.75x | 17483 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.0423 | 100.00 | +0.38% | 8.76x | 33062 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.12069 | 93.60 | +0.20% | 9.64x | 14329 | STRONG 97/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1564.65 | 75.76 | +0.08% | 1.35x | 39710 | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | AERO/USD | 0.3965 | 75.71 | +0.23% | 4.50x | 2304 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CC/USD, ALGO/USD, NIGHT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
