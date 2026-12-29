# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:52:25.287091+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52514107213
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 543c6f82b408c0336c71b5aa12e03f032841887e (atomic ledger/results publication)
**Ledger generation:** 5798 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003385 | 92.630 | 73.602 | +6.75% | +0.81% | 2.84x | 8.9 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09618 | 87.951 | 89.816 | +8.68% | +0.27% | 0.68x | 3.1 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 38.309 | 76.199 | 81.324 | +4.34% | +0.35% | 0.31x | 8.1 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10834 | 64.896 | 50.909 | +1.62% | -0.20% | 5.87x | 10.1 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00039793 | 64.195 | 66.445 | +7.03% | -1.11% | 1.33x | 21.4 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ZEREBRO/USD | 0.02226 | 60.153 | 64.574 | +6.56% | +0.23% | 0.45x | 22.5 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.2312 | 53.181 | 60.241 | +1.13% | +0.24% | 0.17x | 5.4 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.72103 | 46.342 | 41.984 | +0.40% | +0.27% | 1.30x | 8.3 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ZAMA/USD | 0.02971 | 44.500 | 46.454 | +2.66% | +0.10% | 0.75x | 6.7 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286651 | 43.144 | 43.387 | +0.83% | +0.14% | 0.91x | 1.2 | 2026-12-29T11:52:17.611911+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.816 | 0.09618 | +0.27% | 0.68x |
| 2 | VVV/USD | 81.324 | 38.309 | +0.35% | 0.31x |
| 3 | PENGU/USD | 73.602 | 0.003385 | +0.81% | 2.84x |
| 4 | AKE/USD | 66.445 | 0.00039793 | -1.11% | 1.33x |
| 5 | ZEREBRO/USD | 64.574 | 0.02226 | +0.23% | 0.45x |
| 6 | NEAR/USD | 60.241 | 2.2312 | +0.24% | 0.17x |
| 7 | ALGO/USD | 50.909 | 0.10834 | -0.20% | 5.87x |
| 8 | ZAMA/USD | 46.454 | 0.02971 | +0.10% | 0.75x |
| 9 | TRX/USD | 43.387 | 0.286651 | +0.14% | 0.91x |
| 10 | DGAI/USD | 41.984 | 0.72103 | +0.27% | 1.30x |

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

- Persisted scans: 5798; predictions: 55666; observations: 3501409.
- Matured sampled outcomes across 1/6/24/48h: 169407; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52514107213 · **Generation:** 5798 · **Legacy run:** 52514107213
**Main quote time:** 2026-12-29T11:52:25.287091+00:00 · **Legacy report time:** 2026-12-29T11:52:59.365726+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003385 | 92.63 | +0.81% | 2.84x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | CC/USD | 0.09618 | 87.95 | +0.27% | 0.68x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD | 38.309 | 76.20 | +0.35% | 0.31x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD | 0.10834 | 64.90 | -0.20% | 5.87x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 5 | AKE/USD | 0.00039793 | 64.20 | -1.11% | 1.33x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 6 | ZEREBRO/USD | 0.02226 | 60.15 | +0.23% | 0.45x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 7 | NEAR/USD | 2.2312 | 53.18 | +0.24% | 0.17x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | DGAI/USD | 0.72103 | 46.34 | +0.27% | 1.30x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 9 | ZAMA/USD | 0.02971 | 44.50 | +0.10% | 0.75x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 10 | TRX/USD | 0.286651 | 43.14 | +0.14% | 0.91x | WEAK 42/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003385 | 79.13 | +0.81% | 2.84x | 2344 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
