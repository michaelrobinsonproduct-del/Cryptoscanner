# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:24:35.717201+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48251037490
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da4f4903a38a1f24fde738c60e4105857d4aad3b (atomic ledger/results publication)
**Ledger generation:** 3514 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48273.9 | 89.740 | 69.496 | +2.07% | +1.05% | 5.05x | 0.0 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.79816 | 84.426 | 63.316 | +1.22% | +1.22% | 4.08x | 0.5 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 60.39 | 83.464 | 62.500 | +1.19% | +1.19% | 2.91x | 1.7 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 778.96 | 82.727 | 59.998 | +1.20% | +1.55% | 6.23x | 6.8 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | USELESS/USD | 0.0867 | 82.530 | 64.431 | +9.44% | +3.12% | 1.25x | 33.6 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | MODERATE 66/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 60.2 | 82.502 | 64.554 | +1.48% | +0.96% | 2.31x | 1.7 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1438.63 | 79.573 | 59.988 | +0.72% | +0.92% | 4.79x | 0.1 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | PONS/USD | 0.1194 | 76.855 | 67.835 | +10.45% | +1.20% | 1.30x | 16.8 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0488537 | 74.374 | 53.353 | +0.68% | +1.20% | 11.78x | 0.6 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ADA/USD | 0.129013 | 73.347 | 58.363 | +1.17% | +0.92% | 2.04x | 4.2 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XMR/USD | 349.75 | 71.915 | 56.886 | +0.84% | +0.01% | 4.11x | 8.0 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.738e-06 | 70.898 | 50.450 | +1.05% | +1.09% | 6.40x | 5.4 | 2026-12-09T07:24:28.020046+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 69.496 | 48273.9 | +1.05% | 5.05x |
| 2 | PONS/USD | 67.835 | 0.1194 | +1.20% | 1.30x |
| 3 | HYPE/USD | 64.554 | 60.2 | +0.96% | 2.31x |
| 4 | USELESS/USD | 64.431 | 0.0867 | +3.12% | 1.25x |
| 5 | XRP/USD | 63.316 | 0.79816 | +1.22% | 4.08x |
| 6 | SOL/USD | 62.500 | 60.39 | +1.19% | 2.91x |
| 7 | ZEC/USD | 59.998 | 778.96 | +1.55% | 6.23x |
| 8 | ETH/USD | 59.988 | 1438.63 | +0.92% | 4.79x |
| 9 | ADA/USD | 58.363 | 0.129013 | +0.92% | 2.04x |
| 10 | XMR/USD | 56.886 | 349.75 | +0.01% | 4.11x |
| 11 | XDG/USD | 53.353 | 0.0488537 | +1.20% | 11.78x |
| 12 | PEPE/USD | 50.450 | 3.738e-06 | +1.09% | 6.40x |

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

- Persisted scans: 3514; predictions: 32896; observations: 2130029.
- Matured sampled outcomes across 1/6/24/48h: 93018; gap abstentions: 35629. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48251037490 · **Generation:** 3514 · **Legacy run:** 48251037490
**Main quote time:** 2026-12-09T07:24:35.717201+00:00 · **Legacy report time:** 2026-12-09T07:25:11.443740+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48273.9 | 89.74 | +1.05% | 5.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79816 | 84.43 | +1.22% | 4.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 60.39 | 83.46 | +1.19% | 2.91x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 778.96 | 82.73 | +1.55% | 6.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | USELESS/USD | 0.0867 | 82.53 | +3.12% | 1.25x | MODERATE 66/100 | EXTREME 89/100 | Do nothing |
| 6 | HYPE/USD ⭐ | 60.2 | 82.50 | +0.96% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1438.63 | 79.57 | +0.92% | 4.79x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | PONS/USD ⭐ | 0.1194 | 76.86 | +1.20% | 1.30x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 9 | XDG/USD | 0.0488537 | 74.37 | +1.20% | 11.78x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 10 | ADA/USD | 0.129013 | 73.35 | +0.92% | 2.04x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | XMR/USD | 349.75 | 71.92 | +0.01% | 4.11x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | PEPE/USD | 3.738e-06 | 70.90 | +1.09% | 6.40x | STRONG 90/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79867 | 73.92 | +0.24% | 4.28x | 27573 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 60.22 | 73.74 | +0.42% | 2.40x | 12578 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.1192 | 71.43 | +0.59% | 1.72x | 2166 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 777.15 | 68.02 | +0.79% | 7.00x | 19341 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XRP/USD, ZEC/USD, HYPE/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
