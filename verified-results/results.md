# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T02:05:04.224393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52882191728
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 709d103bb9a36891bc93167bfb629ae6b29e53c4 (atomic ledger/results publication)
**Ledger generation:** 6005 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003771 | 96.813 | 88.245 | +6.17% | +0.59% | 1.56x | 2.7 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ACU/USD | 0.1129 | 92.996 | 78.237 | +7.42% | +3.00% | 0.97x | 8.9 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LINK/USD | 7.79302 | 83.189 | 67.430 | +2.11% | +0.15% | 3.58x | 4.7 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 68.21 | 73.000 | 75.115 | +3.08% | +0.60% | 0.49x | 2.9 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.6273 | 70.163 | 74.377 | +3.07% | +0.33% | 0.42x | 4.2 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 50677.9 | 66.918 | 65.227 | +1.46% | -0.04% | 1.19x | 0.0 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1636.34 | 66.899 | 73.311 | +2.62% | +0.36% | 0.18x | 0.1 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003629 | 66.844 | 75.524 | +4.22% | -0.36% | 0.31x | 8.2 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5652 | 66.233 | 65.581 | +1.76% | +0.27% | 0.93x | 3.5 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DRV/USD | 0.33133 | 65.713 | 78.496 | +6.57% | -0.87% | 0.16x | 0.3 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XLM/USD | 0.109693 | 63.524 | 63.282 | +1.31% | -0.06% | 1.05x | 1.7 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | LTC/USD | 40.92 | 63.269 | 65.801 | +1.89% | +0.19% | 0.65x | 4.9 | 2026-12-31T02:04:56.287621+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PENGU/USD | 88.245 | 0.003771 | +0.59% | 1.56x |
| 2 | DRV/USD | 78.496 | 0.33133 | -0.87% | 0.16x |
| 3 | ACU/USD | 78.237 | 0.1129 | +3.00% | 0.97x |
| 4 | PUMP/USD | 75.524 | 0.003629 | -0.36% | 0.31x |
| 5 | HYPE/USD | 75.115 | 68.21 | +0.60% | 0.49x |
| 6 | NEAR/USD | 74.377 | 2.6273 | +0.33% | 0.42x |
| 7 | ETH/USD | 73.311 | 1636.34 | +0.36% | 0.18x |
| 8 | LINK/USD | 67.430 | 7.79302 | +0.15% | 3.58x |
| 9 | LTC/USD | 65.801 | 40.92 | +0.19% | 0.65x |
| 10 | SUI/USD | 65.581 | 0.5652 | +0.27% | 0.93x |
| 11 | XBT/USD | 65.227 | 50677.9 | -0.04% | 1.19x |
| 12 | XLM/USD | 63.282 | 0.109693 | -0.06% | 1.05x |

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

- Persisted scans: 6005; predictions: 58080; observations: 3626556.
- Matured sampled outcomes across 1/6/24/48h: 177785; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1183 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52882191728 · **Generation:** 6005 · **Legacy run:** 52882191728
**Main quote time:** 2026-12-31T02:05:04.224393+00:00 · **Legacy report time:** 2026-12-31T02:05:36.642868+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003771 | 96.81 | +0.59% | 1.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ACU/USD | 0.1129 | 93.00 | +3.00% | 0.97x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 3 | LINK/USD | 7.79302 | 83.19 | +0.15% | 3.58x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 68.21 | 73.00 | +0.60% | 0.49x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.6273 | 70.16 | +0.33% | 0.42x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 50677.9 | 66.92 | -0.04% | 1.19x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1636.34 | 66.90 | +0.36% | 0.18x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | PUMP/USD | 0.003629 | 66.84 | -0.36% | 0.31x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5652 | 66.23 | +0.27% | 0.93x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | DRV/USD | 0.33133 | 65.71 | -0.87% | 0.16x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 11 | XLM/USD | 0.109693 | 63.52 | -0.06% | 1.05x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | LTC/USD | 40.92 | 63.27 | +0.19% | 0.65x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003779 | 94.78 | +2.31% | 3.12x | 8785 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
