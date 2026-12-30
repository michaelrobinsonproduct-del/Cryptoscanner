# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T21:16:10.567801+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52840486741
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f026446818b17dae21c93aa81ccfdd018a21fdc9 (atomic ledger/results publication)
**Ledger generation:** 5983 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09454 | 94.999 | 92.702 | +5.54% | +1.09% | 0.68x | 2.1 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.7697 | 93.199 | 91.654 | +5.69% | +0.39% | 0.96x | 6.3 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5241 | 92.528 | 97.425 | +10.73% | +0.07% | 0.47x | 5.2 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 948.91 | 92.207 | 98.262 | +9.72% | -0.78% | 0.79x | 3.5 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1558.96 | 80.861 | 65.344 | +1.48% | +0.10% | 2.55x | 0.1 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04208 | 69.242 | 75.595 | +3.11% | -0.12% | 0.42x | 2.4 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.353 | 68.123 | 80.260 | +7.00% | -1.05% | 0.31x | 12.8 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.11628 | 59.353 | 68.254 | +2.32% | -0.53% | 0.37x | 6.0 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48375.8 | 59.107 | 60.132 | +0.73% | +0.33% | 0.73x | 0.0 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | POL/USD | 0.0564 | 52.785 | 58.697 | +4.27% | +0.71% | 0.05x | 5.3 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5231 | 51.982 | 40.130 | +0.93% | +0.58% | 1.90x | 5.7 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.804e-06 | 51.284 | 42.799 | +0.96% | -0.44% | 2.07x | 5.2 | 2026-12-30T21:16:01.005075+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.262 | 948.91 | -0.78% | 0.79x |
| 2 | NEAR/USD | 97.425 | 2.5241 | +0.07% | 0.47x |
| 3 | CC/USD | 92.702 | 0.09454 | +1.09% | 0.68x |
| 4 | UNI/USD | 91.654 | 4.7697 | +0.39% | 0.96x |
| 5 | LIGHTER/USD | 80.260 | 2.353 | -1.05% | 0.31x |
| 6 | NIGHT/USD | 75.595 | 0.04208 | -0.12% | 0.42x |
| 7 | ALGO/USD | 68.254 | 0.11628 | -0.53% | 0.37x |
| 8 | ETH/USD | 65.344 | 1558.96 | +0.10% | 2.55x |
| 9 | XBT/USD | 60.132 | 48375.8 | +0.33% | 0.73x |
| 10 | POL/USD | 58.697 | 0.0564 | +0.71% | 0.05x |
| 11 | PEPE/USD | 42.799 | 3.804e-06 | -0.44% | 2.07x |
| 12 | DOT/USD | 40.130 | 0.5231 | +0.58% | 1.90x |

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

- Persisted scans: 5983; predictions: 57822; observations: 3613236.
- Matured sampled outcomes across 1/6/24/48h: 176703; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52840486741 · **Generation:** 5983 · **Legacy run:** 52840486741
**Main quote time:** 2026-12-30T21:16:10.567801+00:00 · **Legacy report time:** 2026-12-30T21:17:02.302969+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09454 | 95.00 | +1.09% | 0.68x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD | 4.7697 | 93.20 | +0.39% | 0.96x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.5241 | 92.53 | +0.07% | 0.47x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 948.91 | 92.21 | -0.78% | 0.79x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD ⭐ | 1558.96 | 80.86 | +0.10% | 2.55x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.04208 | 69.24 | -0.12% | 0.42x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | LIGHTER/USD | 2.353 | 68.12 | -1.05% | 0.31x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 8 | ALGO/USD | 0.11628 | 59.35 | -0.53% | 0.37x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48375.8 | 59.11 | +0.33% | 0.73x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | POL/USD | 0.0564 | 52.79 | +0.71% | 0.05x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 11 | DOT/USD | 0.5231 | 51.98 | +0.58% | 1.90x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | PEPE/USD | 3.804e-06 | 51.28 | -0.44% | 2.07x | MODERATE 56/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1558.33 | 75.69 | +0.10% | 2.55x | 39765 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
