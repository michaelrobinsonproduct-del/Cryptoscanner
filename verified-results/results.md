# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:48:01.037687+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49554309490
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4b96c51863f1f026c13c13651e03799a0768c8f6 (atomic ledger/results publication)
**Ledger generation:** 4251 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0986 | 105.265 | 92.781 | +8.35% | +1.01% | 1.74x | 13.2 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03594 | 92.255 | 79.469 | +4.45% | +0.03% | 2.26x | 2.8 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.07438 | 85.780 | 75.149 | +6.33% | +1.26% | 1.43x | 14.8 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.122218 | 78.894 | 70.850 | +3.84% | +0.17% | 1.72x | 6.9 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.75472 | 77.957 | 63.705 | +1.25% | -0.15% | 2.91x | 0.1 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MON/USD | 0.00765 | 72.931 | 70.885 | +5.23% | -0.65% | 1.53x | 13.1 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 7 | BNB/USD | 436.37 | 72.434 | 56.367 | +0.36% | +0.21% | 105.45x | 2.3 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | INJ/USD | 4.81 | 70.075 | 66.565 | +4.04% | -0.39% | 1.55x | 8.3 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.5442 | 66.879 | 71.472 | +6.18% | -0.01% | 0.54x | 15.6 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | XBT/USD | 45817.7 | 63.760 | 56.792 | +0.26% | +0.10% | 1.65x | 0.0 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1397.03 | 60.759 | 61.779 | +0.97% | -0.33% | 1.06x | 0.1 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | STRK/USD | 0.04447 | 60.689 | 67.112 | +5.06% | -0.62% | 0.67x | 24.8 | 2026-12-15T13:47:54.201282+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.781 | 0.0986 | +1.01% | 1.74x |
| 2 | NIGHT/USD | 79.469 | 0.03594 | +0.03% | 2.26x |
| 3 | CC/USD | 75.149 | 0.07438 | +1.26% | 1.43x |
| 4 | PEARL/USD | 71.472 | 1.5442 | -0.01% | 0.54x |
| 5 | MON/USD | 70.885 | 0.00765 | -0.65% | 1.53x |
| 6 | ADA/USD | 70.850 | 0.122218 | +0.17% | 1.72x |
| 7 | STRK/USD | 67.112 | 0.04447 | -0.62% | 0.67x |
| 8 | INJ/USD | 66.565 | 4.81 | -0.39% | 1.55x |
| 9 | XRP/USD | 63.705 | 0.75472 | -0.15% | 2.91x |
| 10 | ETH/USD | 61.779 | 1397.03 | -0.33% | 1.06x |
| 11 | XBT/USD | 56.792 | 45817.7 | +0.10% | 1.65x |
| 12 | BNB/USD | 56.367 | 436.37 | +0.21% | 105.45x |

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

- Persisted scans: 4251; predictions: 40924; observations: 2571138.
- Matured sampled outcomes across 1/6/24/48h: 121697; gap abstentions: 37449. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49554309490 · **Generation:** 4251 · **Legacy run:** 49554309490
**Main quote time:** 2026-12-15T13:48:01.037687+00:00 · **Legacy report time:** 2026-12-15T13:48:26.482411+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0986 | 105.27 | +1.01% | 1.74x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03594 | 92.26 | +0.03% | 2.26x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.07438 | 85.78 | +1.26% | 1.43x | STRONG 93/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD ⭐ | 0.122218 | 78.89 | +0.17% | 1.72x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.75472 | 77.96 | -0.15% | 2.91x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | MON/USD | 0.00765 | 72.93 | -0.65% | 1.53x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 7 | BNB/USD | 436.37 | 72.43 | +0.21% | 105.45x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | INJ/USD | 4.81 | 70.08 | -0.39% | 1.55x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | PEARL/USD | 1.5442 | 66.88 | -0.01% | 0.54x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 10 | XBT/USD | 45817.7 | 63.76 | +0.10% | 1.65x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1397.03 | 60.76 | -0.33% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | STRK/USD | 0.04447 | 60.69 | -0.62% | 0.67x | WEAK 25/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09852 | 90.62 | +1.01% | 1.74x | 10578 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.122206 | 86.29 | +0.17% | 1.72x | 7714 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | CRV/USD | 0.12186 | 82.63 | +0.60% | 2.99x | 4767 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07413 | 80.44 | +1.26% | 1.43x | 6303 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD, CC/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
