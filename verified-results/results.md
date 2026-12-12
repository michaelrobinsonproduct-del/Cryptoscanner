# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T22:45:42.596046+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49035580349
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 265dc17cea6bd64a7676e7a4fa3f86d0c2c6b85a (atomic ledger/results publication)
**Ledger generation:** 3945 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 342.21 | 78.829 | 61.806 | +1.22% | +0.60% | 2.40x | 2.0 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 124.64 | 77.554 | 87.384 | +9.46% | -0.47% | 0.25x | 6.4 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZEC/USD | 725.31 | 75.687 | 62.138 | +1.17% | -0.29% | 2.94x | 2.1 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.02 | 72.212 | 55.792 | +0.35% | +0.28% | 8.01x | 3.3 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 39.83 | 71.838 | 74.929 | +3.03% | +0.00% | 0.69x | 2.5 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.83121 | 71.387 | 73.532 | +8.23% | +0.18% | 0.69x | 31.7 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XBT/USD | 48055.4 | 67.016 | 71.735 | +2.39% | -0.11% | 0.58x | 0.0 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1469.43 | 61.938 | 64.933 | +1.42% | -0.04% | 0.72x | 0.1 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78282 | 61.909 | 62.511 | +1.13% | -0.08% | 0.98x | 0.8 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5814 | 61.390 | 46.045 | +0.73% | +0.07% | 4.99x | 1.7 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TNSR/USD | 0.01584 | 57.159 | 63.290 | +7.10% | -0.57% | 0.67x | 25.3 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | SOL/USD | 57.67 | 56.132 | 57.909 | +0.66% | -0.05% | 0.85x | 3.5 | 2026-12-12T22:45:36.118546+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 87.384 | 124.64 | -0.47% | 0.25x |
| 2 | LTC/USD | 74.929 | 39.83 | +0.00% | 0.69x |
| 3 | DGAI/USD | 73.532 | 0.83121 | +0.18% | 0.69x |
| 4 | XBT/USD | 71.735 | 48055.4 | -0.11% | 0.58x |
| 5 | ETH/USD | 64.933 | 1469.43 | -0.04% | 0.72x |
| 6 | TNSR/USD | 63.290 | 0.01584 | -0.57% | 0.67x |
| 7 | XRP/USD | 62.511 | 0.78282 | -0.08% | 0.98x |
| 8 | ZEC/USD | 62.138 | 725.31 | -0.29% | 2.94x |
| 9 | XMR/USD | 61.806 | 342.21 | +0.60% | 2.40x |
| 10 | SOL/USD | 57.909 | 57.67 | -0.05% | 0.85x |
| 11 | HYPE/USD | 55.792 | 60.02 | +0.28% | 8.01x |
| 12 | SUI/USD | 46.045 | 0.5814 | +0.07% | 4.99x |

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

- Persisted scans: 3945; predictions: 37577; observations: 2387246.
- Matured sampled outcomes across 1/6/24/48h: 109448; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 879 (sampled only; not a success-rate estimate).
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

**Writer:** 49035580349 · **Generation:** 3945 · **Legacy run:** 49035580349
**Main quote time:** 2026-12-12T22:45:42.596046+00:00 · **Legacy report time:** 2026-12-12T22:46:25.221212+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 342.21 | 78.83 | +0.60% | 2.40x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD | 124.64 | 77.55 | -0.47% | 0.25x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZEC/USD | 725.31 | 75.69 | -0.29% | 2.94x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 60.02 | 72.21 | +0.28% | 8.01x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 39.83 | 71.84 | +0.00% | 0.69x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.83121 | 71.39 | +0.18% | 0.69x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 7 | XBT/USD | 48055.4 | 67.02 | -0.11% | 0.58x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1469.43 | 61.94 | -0.04% | 0.72x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.78282 | 61.91 | -0.08% | 0.98x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5814 | 61.39 | +0.07% | 4.99x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | TNSR/USD | 0.01584 | 57.16 | -0.57% | 0.67x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 12 | SOL/USD | 57.67 | 56.13 | -0.05% | 0.85x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
