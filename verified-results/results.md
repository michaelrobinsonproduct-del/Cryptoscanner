# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:59:19.050516+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52690354185
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 058a162a31e66a50ff7d7b7c6853fb6bc77a1e9f (atomic ledger/results publication)
**Ledger generation:** 5903 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09502 | 90.041 | 92.665 | +6.07% | +0.29% | 0.59x | 6.3 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 936.74 | 84.875 | 97.704 | +8.31% | -0.80% | 0.12x | 4.6 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003532 | 82.433 | 85.296 | +7.78% | +0.46% | 0.48x | 11.3 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003505 | 80.953 | 61.634 | +2.70% | +0.86% | 5.71x | 5.7 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04323 | 78.159 | 84.253 | +5.93% | -0.48% | 0.63x | 9.2 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | STRK/USD | 0.06443 | 75.608 | 83.046 | +9.80% | -1.38% | 0.95x | 20.2 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1573.55 | 65.071 | 71.992 | +2.43% | +0.07% | 0.27x | 0.1 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 48623.2 | 62.387 | 63.738 | +1.25% | +0.05% | 0.84x | 0.0 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 4.6324 | 61.709 | 68.238 | +2.64% | +0.57% | 0.06x | 3.5 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 60.11 | 61.601 | 63.729 | +1.37% | -0.08% | 0.83x | 1.7 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.92 | 60.194 | 66.560 | +1.76% | +0.33% | 0.20x | 1.5 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75593 | 53.733 | 60.297 | +0.84% | -0.15% | 0.42x | 1.2 | 2026-12-30T05:59:10.709080+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.704 | 936.74 | -0.80% | 0.12x |
| 2 | CC/USD | 92.665 | 0.09502 | +0.29% | 0.59x |
| 3 | PENGU/USD | 85.296 | 0.003532 | +0.46% | 0.48x |
| 4 | NIGHT/USD | 84.253 | 0.04323 | -0.48% | 0.63x |
| 5 | STRK/USD | 83.046 | 0.06443 | -1.38% | 0.95x |
| 6 | ETH/USD | 71.992 | 1573.55 | +0.07% | 0.27x |
| 7 | UNI/USD | 68.238 | 4.6324 | +0.57% | 0.06x |
| 8 | HYPE/USD | 66.560 | 65.92 | +0.33% | 0.20x |
| 9 | XBT/USD | 63.738 | 48623.2 | +0.05% | 0.84x |
| 10 | SOL/USD | 63.729 | 60.11 | -0.08% | 0.83x |
| 11 | PUMP/USD | 61.634 | 0.003505 | +0.86% | 5.71x |
| 12 | XRP/USD | 60.297 | 0.75593 | -0.15% | 0.42x |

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

- Persisted scans: 5903; predictions: 56866; observations: 3564888.
- Matured sampled outcomes across 1/6/24/48h: 173321; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52690354185 · **Generation:** 5903 · **Legacy run:** 52690354185
**Main quote time:** 2026-12-30T05:59:19.050516+00:00 · **Legacy report time:** 2026-12-30T05:59:57.563310+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09502 | 90.04 | +0.29% | 0.59x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 936.74 | 84.87 | -0.80% | 0.12x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | PENGU/USD | 0.003532 | 82.43 | +0.46% | 0.48x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | PUMP/USD | 0.003505 | 80.95 | +0.86% | 5.71x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.04323 | 78.16 | -0.48% | 0.63x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | STRK/USD | 0.06443 | 75.61 | -1.38% | 0.95x | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing |
| 7 | ETH/USD | 1573.55 | 65.07 | +0.07% | 0.27x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 48623.2 | 62.39 | +0.05% | 0.84x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 4.6324 | 61.71 | +0.57% | 0.06x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 60.11 | 61.60 | -0.08% | 0.83x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | HYPE/USD | 65.92 | 60.19 | +0.33% | 0.20x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.75593 | 53.73 | -0.15% | 0.42x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2478 | 66.38 | +0.61% | 1.11x | 2598 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
