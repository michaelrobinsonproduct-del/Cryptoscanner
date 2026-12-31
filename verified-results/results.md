# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T08:36:08.421144+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52931631271
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60ef9c9bd30bd6bd1cb010b2e72a1c0423e5db80 (atomic ledger/results publication)
**Ledger generation:** 6033 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.67 | 106.957 | 90.590 | +5.29% | +0.27% | 11.73x | 2.9 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.08086 | 104.338 | 93.800 | +9.88% | +0.56% | 1.77x | 12.4 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.10605 | 101.476 | 98.114 | +8.96% | -1.17% | 1.92x | 3.8 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 4 | ATOM/USD | 1.0169 | 98.286 | 71.351 | +11.04% | +2.39% | 4.27x | 10.8 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 99/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | DASH/USD | 36.161 | 95.647 | 90.526 | +5.69% | -0.16% | 1.59x | 8.6 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 1046.4 | 92.621 | 97.372 | +7.50% | +0.57% | 0.24x | 5.3 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1638.88 | 90.322 | 74.426 | +2.78% | +0.18% | 4.26x | 0.1 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6189 | 87.518 | 73.977 | +2.74% | +0.10% | 2.30x | 0.4 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 41.64 | 81.983 | 79.596 | +3.69% | +0.63% | 0.92x | 2.4 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.003604 | 79.841 | 71.549 | +3.50% | +0.36% | 1.65x | 8.3 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XBT/USD | 51086.7 | 68.113 | 70.956 | +2.28% | +0.11% | 0.66x | 0.0 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5669 | 61.943 | 68.611 | +2.07% | +0.07% | 0.30x | 1.8 | 2026-12-31T08:36:00.113534+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.114 | 0.10605 | -1.17% | 1.92x |
| 2 | ZEC/USD | 97.372 | 1046.4 | +0.57% | 0.24x |
| 3 | STRK/USD | 93.800 | 0.08086 | +0.56% | 1.77x |
| 4 | HYPE/USD | 90.590 | 69.67 | +0.27% | 11.73x |
| 5 | DASH/USD | 90.526 | 36.161 | -0.16% | 1.59x |
| 6 | LTC/USD | 79.596 | 41.64 | +0.63% | 0.92x |
| 7 | ETH/USD | 74.426 | 1638.88 | +0.18% | 4.26x |
| 8 | NEAR/USD | 73.977 | 2.6189 | +0.10% | 2.30x |
| 9 | PUMP/USD | 71.549 | 0.003604 | +0.36% | 1.65x |
| 10 | ATOM/USD | 71.351 | 1.0169 | +2.39% | 4.27x |
| 11 | XBT/USD | 70.956 | 51086.7 | +0.11% | 0.66x |
| 12 | SUI/USD | 68.611 | 0.5669 | +0.07% | 0.30x |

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

- Persisted scans: 6033; predictions: 58416; observations: 3643508.
- Matured sampled outcomes across 1/6/24/48h: 179367; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1227 (sampled only; not a success-rate estimate).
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

**Writer:** 52931631271 · **Generation:** 6033 · **Legacy run:** 52931631271
**Main quote time:** 2026-12-31T08:36:08.421144+00:00 · **Legacy report time:** 2026-12-31T08:36:55.654901+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.67 | 106.96 | +0.27% | 11.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08086 | 104.34 | +0.56% | 1.77x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD | 0.10605 | 101.48 | -1.17% | 1.92x | STRONG 70/100 | HIGH 65/100 | Watch |
| 4 | ATOM/USD | 1.0169 | 98.29 | +2.39% | 4.27x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 5 | DASH/USD | 36.161 | 95.65 | -0.16% | 1.59x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 1046.4 | 92.62 | +0.57% | 0.24x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD ⭐ | 1638.88 | 90.32 | +0.18% | 4.26x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.6189 | 87.52 | +0.10% | 2.30x | STRONG 99/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 41.64 | 81.98 | +0.63% | 0.92x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | PUMP/USD ⭐ | 0.003604 | 79.84 | +0.36% | 1.65x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 11 | XBT/USD | 51086.7 | 68.11 | +0.11% | 0.66x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5669 | 61.94 | +0.07% | 0.30x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.61 | 100.00 | +0.27% | 11.73x | 17076 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1638.2 | 93.26 | +0.18% | 4.26x | 49790 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.08099 | 89.77 | +0.56% | 1.77x | 21280 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.6176 | 85.95 | +0.10% | 2.30x | 31211 | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.003604 | 80.43 | +0.36% | 1.65x | 7150 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD | 0.048099 | 79.31 | +0.28% | 1.29x | 6932 | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.129634 | 75.57 | +0.31% | 1.54x | 8812 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, STRK/USD, ETH/USD, NEAR/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
