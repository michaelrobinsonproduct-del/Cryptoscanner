# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T04:12:22.151059+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50441162935
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 40a32d7621692c81e59515c3a8b92af53013a3a8 (atomic ledger/results publication)
**Ledger generation:** 4646 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2552 | 102.563 | 76.291 | +8.78% | +2.25% | 3.25x | 11.8 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 59.79 | 95.314 | 79.645 | +3.64% | +0.13% | 6.85x | 1.7 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03813 | 85.870 | 91.174 | +6.27% | -0.21% | 0.57x | 2.6 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002897 | 84.841 | 78.740 | +5.61% | +0.45% | 1.38x | 10.4 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1554.53 | 83.785 | 73.422 | +2.64% | -0.20% | 2.14x | 0.1 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79251 | 79.646 | 75.165 | +2.92% | +0.34% | 1.28x | 0.5 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.609 | 77.538 | 75.168 | +3.12% | +0.10% | 1.19x | 3.3 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEPE/USD | 4.117e-06 | 76.146 | 74.897 | +3.99% | -0.48% | 1.37x | 4.9 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.121484 | 74.187 | 73.426 | +2.92% | +0.78% | 0.69x | 4.0 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 681.01 | 74.176 | 59.683 | +0.91% | -0.10% | 3.28x | 3.4 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LTC/USD | 42.93 | 74.047 | 73.103 | +2.75% | +0.42% | 0.88x | 2.3 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.437 | 73.984 | 77.221 | +3.53% | +0.12% | 0.62x | 4.9 | 2026-12-19T04:12:15.842911+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.174 | 0.03813 | -0.21% | 0.57x |
| 2 | SOL/USD | 79.645 | 59.79 | +0.13% | 6.85x |
| 3 | PUMP/USD | 78.740 | 0.002897 | +0.45% | 1.38x |
| 4 | NEAR/USD | 77.221 | 2.437 | +0.12% | 0.62x |
| 5 | WLD/USD | 76.291 | 0.2552 | +2.25% | 3.25x |
| 6 | SUI/USD | 75.168 | 0.609 | +0.10% | 1.19x |
| 7 | XRP/USD | 75.165 | 0.79251 | +0.34% | 1.28x |
| 8 | PEPE/USD | 74.897 | 4.117e-06 | -0.48% | 1.37x |
| 9 | XLM/USD | 73.426 | 0.121484 | +0.78% | 0.69x |
| 10 | ETH/USD | 73.422 | 1554.53 | -0.20% | 2.14x |
| 11 | LTC/USD | 73.103 | 42.93 | +0.42% | 0.88x |
| 12 | ZEC/USD | 59.683 | 681.01 | -0.10% | 3.28x |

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

- Persisted scans: 4646; predictions: 45616; observations: 2807631.
- Matured sampled outcomes across 1/6/24/48h: 135238; gap abstentions: 43366. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50441162935 · **Generation:** 4646 · **Legacy run:** 50441162935
**Main quote time:** 2026-12-19T04:12:22.151059+00:00 · **Legacy report time:** 2026-12-19T04:12:58.656548+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2552 | 102.56 | +2.25% | 3.25x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.79 | 95.31 | +0.13% | 6.85x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.03813 | 85.87 | -0.21% | 0.57x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002897 | 84.84 | +0.45% | 1.38x | STRONG 92/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1554.53 | 83.79 | -0.20% | 2.14x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79251 | 79.65 | +0.34% | 1.28x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD ⭐ | 0.609 | 77.54 | +0.10% | 1.19x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | PEPE/USD | 4.117e-06 | 76.15 | -0.48% | 1.37x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.121484 | 74.19 | +0.78% | 0.69x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 681.01 | 74.18 | -0.10% | 3.28x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 11 | LTC/USD | 42.93 | 74.05 | +0.42% | 0.88x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 12 | NEAR/USD | 2.437 | 73.98 | +0.12% | 0.62x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.78 | 100.00 | +0.13% | 6.85x | 41223 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79257 | 88.98 | +0.34% | 1.28x | 44587 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.609 | 87.15 | +0.10% | 1.19x | 6799 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002892 | 81.65 | +0.45% | 1.38x | 5816 | STRONG 91/100 | HIGH 61/100 | Watch |

**Same-run overlap:** SOL/USD, PUMP/USD, XRP/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
