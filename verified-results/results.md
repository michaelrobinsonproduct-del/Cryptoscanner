# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T08:27:02.973889+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49752107322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9e824e24cd985791d9286ea4937eb3e939fe5be9 (atomic ledger/results publication)
**Ledger generation:** 4358 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.24 | 94.712 | 78.383 | +3.56% | +0.27% | 16.78x | 3.1 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.284 | 92.286 | 82.954 | +5.50% | +0.67% | 1.60x | 9.9 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 150.6268 | 89.286 | 81.052 | +4.30% | -0.34% | 1.99x | 8.2 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.571e-06 | 77.619 | 64.492 | +3.30% | +0.73% | 1.95x | 2.8 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.07498 | 75.739 | 56.638 | +2.88% | +0.82% | 6.45x | 4.0 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TRUMP/USD | 0.8213 | 72.486 | 75.841 | +8.35% | +0.44% | 0.44x | 6.1 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | LTC/USD | 42.04 | 68.880 | 77.269 | +3.52% | -0.28% | 0.30x | 4.8 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XMR/USD | 357.46 | 68.517 | 68.814 | +2.33% | -0.15% | 1.04x | 5.0 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1448 | 67.149 | 66.296 | +5.46% | +0.28% | 0.95x | 6.9 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SOL/USD | 55.69 | 62.029 | 65.211 | +1.59% | +0.05% | 0.65x | 1.8 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.624 | 59.760 | 53.780 | +2.44% | -0.25% | 1.72x | 3.6 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1384.2 | 54.801 | 57.522 | +0.37% | -0.15% | 0.80x | 0.1 | 2026-12-16T08:26:54.950988+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.954 | 24.284 | +0.67% | 1.60x |
| 2 | TAO/USD | 81.052 | 150.6268 | -0.34% | 1.99x |
| 3 | HYPE/USD | 78.383 | 64.24 | +0.27% | 16.78x |
| 4 | LTC/USD | 77.269 | 42.04 | -0.28% | 0.30x |
| 5 | TRUMP/USD | 75.841 | 0.8213 | +0.44% | 0.44x |
| 6 | XMR/USD | 68.814 | 357.46 | -0.15% | 1.04x |
| 7 | PONS/USD | 66.296 | 0.1448 | +0.28% | 0.95x |
| 8 | SOL/USD | 65.211 | 55.69 | +0.05% | 0.65x |
| 9 | PEPE/USD | 64.492 | 3.571e-06 | +0.73% | 1.95x |
| 10 | ETH/USD | 57.522 | 1384.2 | -0.15% | 0.80x |
| 11 | CC/USD | 56.638 | 0.07498 | +0.82% | 6.45x |
| 12 | AVAX/USD | 53.780 | 5.624 | -0.25% | 1.72x |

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

- Persisted scans: 4358; predictions: 42190; observations: 2634839.
- Matured sampled outcomes across 1/6/24/48h: 124061; gap abstentions: 39506. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49752107322 · **Generation:** 4358 · **Legacy run:** 49752107322
**Main quote time:** 2026-12-16T08:27:02.973889+00:00 · **Legacy report time:** 2026-12-16T08:27:41.040539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.24 | 94.71 | +0.27% | 16.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.284 | 92.29 | +0.67% | 1.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 150.6268 | 89.29 | -0.34% | 1.99x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.571e-06 | 77.62 | +0.73% | 1.95x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.07498 | 75.74 | +0.82% | 6.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TRUMP/USD | 0.8213 | 72.49 | +0.44% | 0.44x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 7 | LTC/USD | 42.04 | 68.88 | -0.28% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | XMR/USD | 357.46 | 68.52 | -0.15% | 1.04x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | PONS/USD | 0.1448 | 67.15 | +0.28% | 0.95x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 10 | SOL/USD | 55.69 | 62.03 | +0.05% | 0.65x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.624 | 59.76 | -0.25% | 1.72x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1384.2 | 54.80 | -0.15% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.31 | 100.00 | +0.27% | 16.78x | 16401 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.287 | 86.04 | +0.67% | 1.60x | 10066 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.553e-06 | 78.33 | +0.73% | 1.95x | 5039 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | BASED/USD | 0.05145 | 77.89 | +1.20% | 1.26x | 4390 | MODERATE 69/100 | HIGH 66/100 | Watch |
| 5 | CC/USD ⭐ | 0.075 | 76.78 | +0.82% | 6.45x | 6718 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, VVV/USD, PEPE/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
