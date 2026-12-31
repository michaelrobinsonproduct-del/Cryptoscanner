# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T11:31:16.136803+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52955909990
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc5b75c41bfdf2bd55204c348e6117cb8b9443b7 (atomic ledger/results publication)
**Ledger generation:** 6046 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 71.6 | 105.527 | 99.302 | +8.21% | +0.39% | 1.43x | 1.4 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.555 | 102.075 | 86.095 | +6.19% | +0.20% | 4.76x | 7.9 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 1057.97 | 99.043 | 98.487 | +8.69% | -0.76% | 1.44x | 3.0 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DASH/USD | 35.926 | 94.919 | 83.200 | +5.00% | -0.66% | 2.57x | 9.7 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.10572 | 91.715 | 96.218 | +8.62% | +0.27% | 0.41x | 7.6 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STRK/USD | 0.08094 | 88.198 | 93.823 | +9.99% | -0.64% | 0.76x | 12.4 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DRV/USD | 0.3265 | 84.098 | 69.098 | +5.02% | +0.00% | 3.45x | 0.3 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ETH/USD | 1637.6 | 72.510 | 72.978 | +2.70% | +0.01% | 0.95x | 1.8 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6413 | 69.355 | 78.232 | +3.62% | -0.32% | 0.27x | 4.2 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.9745 | 67.741 | 71.587 | +6.41% | -0.17% | 0.70x | 11.3 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | LTC/USD | 41.22 | 66.753 | 72.263 | +2.64% | -0.17% | 0.53x | 2.4 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 51008.4 | 65.544 | 69.858 | +2.12% | -0.13% | 0.63x | 0.0 | 2026-12-31T11:31:09.875654+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.302 | 71.6 | +0.39% | 1.43x |
| 2 | ZEC/USD | 98.487 | 1057.97 | -0.76% | 1.44x |
| 3 | CC/USD | 96.218 | 0.10572 | +0.27% | 0.41x |
| 4 | STRK/USD | 93.823 | 0.08094 | -0.64% | 0.76x |
| 5 | LIGHTER/USD | 86.095 | 2.555 | +0.20% | 4.76x |
| 6 | DASH/USD | 83.200 | 35.926 | -0.66% | 2.57x |
| 7 | NEAR/USD | 78.232 | 2.6413 | -0.32% | 0.27x |
| 8 | ETH/USD | 72.978 | 1637.6 | +0.01% | 0.95x |
| 9 | LTC/USD | 72.263 | 41.22 | -0.17% | 0.53x |
| 10 | ATOM/USD | 71.587 | 0.9745 | -0.17% | 0.70x |
| 11 | XBT/USD | 69.858 | 51008.4 | -0.13% | 0.63x |
| 12 | DRV/USD | 69.098 | 0.3265 | +0.00% | 3.45x |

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

- Persisted scans: 6046; predictions: 58572; observations: 3651372.
- Matured sampled outcomes across 1/6/24/48h: 180064; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1245 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52955909990 · **Generation:** 6046 · **Legacy run:** 52955909990
**Main quote time:** 2026-12-31T11:31:16.136803+00:00 · **Legacy report time:** 2026-12-31T11:32:05.053631+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 71.6 | 105.53 | +0.39% | 1.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.555 | 102.08 | +0.20% | 4.76x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 1057.97 | 99.04 | -0.76% | 1.44x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | DASH/USD | 35.926 | 94.92 | -0.66% | 2.57x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.10572 | 91.71 | +0.27% | 0.41x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | STRK/USD | 0.08094 | 88.20 | -0.64% | 0.76x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 7 | DRV/USD | 0.3265 | 84.10 | +0.00% | 3.45x | STRONG 87/100 | HIGH 60/100 | Watch |
| 8 | ETH/USD | 1637.6 | 72.51 | +0.01% | 0.95x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.6413 | 69.35 | -0.32% | 0.27x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | ATOM/USD | 0.9745 | 67.74 | -0.17% | 0.70x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 11 | LTC/USD | 41.22 | 66.75 | -0.17% | 0.53x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 51008.4 | 65.54 | -0.13% | 0.63x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 71.55 | 97.29 | +0.39% | 1.43x | 17788 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.541 | 88.53 | +0.20% | 4.76x | 7212 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
