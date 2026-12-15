# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:58:54.330983+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49595400264
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5ce0abb5e579a984109d30074bc8d0f14263661 (atomic ledger/results publication)
**Ledger generation:** 4270 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09838 | 88.030 | 95.423 | +8.11% | +0.04% | 0.24x | 9.2 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZBCN/USD | 0.001381 | 85.830 | 64.392 | +6.23% | +1.47% | 2.41x | 21.9 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.102 | 81.791 | 61.153 | +5.63% | +2.02% | 2.05x | 19.1 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03494 | 73.957 | 57.971 | +1.54% | +1.54% | 1.83x | 2.9 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.120331 | 71.567 | 60.122 | +2.23% | +0.31% | 1.99x | 5.1 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | QNT/USD | 114.38 | 68.323 | 64.117 | +2.87% | +0.30% | 1.27x | 7.0 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.5918 | 65.962 | 67.505 | +9.45% | -0.09% | 0.89x | 27.7 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | INJ/USD | 4.717 | 63.942 | 52.075 | +2.03% | +0.17% | 2.10x | 6.4 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.0727 | 62.473 | 62.934 | +3.93% | +0.37% | 0.77x | 6.9 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 6.94574 | 60.741 | 58.175 | +0.81% | +0.64% | 0.94x | 5.0 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | VVV/USD | 22.202 | 60.659 | 65.233 | +3.17% | +0.42% | 0.33x | 10.4 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8154 | 57.458 | 43.804 | +0.60% | +0.60% | 2.06x | 5.8 | 2026-12-15T16:58:45.828579+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.423 | 0.09838 | +0.04% | 0.24x |
| 2 | PEARL/USD | 67.505 | 1.5918 | -0.09% | 0.89x |
| 3 | VVV/USD | 65.233 | 22.202 | +0.42% | 0.33x |
| 4 | ZBCN/USD | 64.392 | 0.001381 | +1.47% | 2.41x |
| 5 | QNT/USD | 64.117 | 114.38 | +0.30% | 1.27x |
| 6 | CC/USD | 62.934 | 0.0727 | +0.37% | 0.77x |
| 7 | LIGHTER/USD | 61.153 | 2.102 | +2.02% | 2.05x |
| 8 | ADA/USD | 60.122 | 0.120331 | +0.31% | 1.99x |
| 9 | LINK/USD | 58.175 | 6.94574 | +0.64% | 0.94x |
| 10 | NIGHT/USD | 57.971 | 0.03494 | +1.54% | 1.83x |
| 11 | INJ/USD | 52.075 | 4.717 | +0.17% | 2.10x |
| 12 | UNI/USD | 43.804 | 3.8154 | +0.60% | 2.06x |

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

- Persisted scans: 4270; predictions: 41152; observations: 2582401.
- Matured sampled outcomes across 1/6/24/48h: 121961; gap abstentions: 37919. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49595400264 · **Generation:** 4270 · **Legacy run:** 49595400264
**Main quote time:** 2026-12-15T16:58:54.330983+00:00 · **Legacy report time:** 2026-12-15T16:59:28.288707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09838 | 88.03 | +0.04% | 0.24x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZBCN/USD ⭐ | 0.001381 | 85.83 | +1.47% | 2.41x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | LIGHTER/USD ⭐ | 2.102 | 81.79 | +2.02% | 2.05x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 4 | NIGHT/USD | 0.03494 | 73.96 | +1.54% | 1.83x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.120331 | 71.57 | +0.31% | 1.99x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | QNT/USD ⭐ | 114.38 | 68.32 | +0.30% | 1.27x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD | 1.5918 | 65.96 | -0.09% | 0.89x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 8 | INJ/USD ⭐ | 4.717 | 63.94 | +0.17% | 2.10x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.0727 | 62.47 | +0.37% | 0.77x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 6.94574 | 60.74 | +0.64% | 0.94x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | VVV/USD | 22.202 | 60.66 | +0.42% | 0.33x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 12 | UNI/USD | 3.8154 | 57.46 | +0.60% | 2.06x | STRONG 84/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.00137 | 81.07 | +1.47% | 2.41x | 3933 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.102 | 73.94 | +2.02% | 2.05x | 1787 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 3 | CRV/USD | 0.12026 | 72.13 | +0.55% | 7.61x | 4460 | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 4 | QNT/USD ⭐ | 114.38 | 68.93 | +0.30% | 1.27x | 7350 | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | INJ/USD ⭐ | 4.711 | 67.12 | +0.17% | 2.10x | 5747 | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD ⭐ | 0.120286 | 67.12 | +0.31% | 1.99x | 7590 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZBCN/USD, LIGHTER/USD, ADA/USD, QNT/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
