# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T08:37:22.000477+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46608196016
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6ea27749f9b62007b3f3e24b8a2657a45124b625 (atomic ledger/results publication)
**Ledger generation:** 2563 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.150295 | 80.592 | 65.302 | +2.12% | +0.06% | 3.10x | 3.5 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6781 | 79.237 | 63.573 | +1.33% | +0.13% | 3.95x | 1.5 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7781 | 77.464 | 62.470 | +4.34% | +0.09% | 2.45x | 10.3 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.2529 | 70.610 | 79.824 | +3.68% | -0.14% | 0.15x | 1.8 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 60785.2 | 66.569 | 69.655 | +2.09% | +0.21% | 0.58x | 0.0 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002911 | 66.537 | 76.293 | +3.85% | -0.03% | 0.04x | 6.9 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1700.43 | 66.335 | 70.519 | +2.22% | +0.08% | 0.54x | 0.1 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 9.34328 | 64.033 | 65.363 | +1.56% | +0.16% | 0.78x | 1.1 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.95222 | 60.897 | 62.467 | +1.10% | +0.11% | 0.79x | 0.4 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07513 | 60.854 | 67.302 | +7.27% | -0.48% | 0.59x | 20.0 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 68.92 | 57.412 | 64.058 | +1.40% | +0.31% | 0.18x | 1.5 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 563.13 | 49.888 | 47.753 | +1.70% | +0.20% | 1.11x | 2.3 | 2026-12-01T08:37:14.902615+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 79.824 | 3.2529 | -0.14% | 0.15x |
| 2 | PUMP/USD | 76.293 | 0.002911 | -0.03% | 0.04x |
| 3 | ETH/USD | 70.519 | 1700.43 | +0.08% | 0.54x |
| 4 | XBT/USD | 69.655 | 60785.2 | +0.21% | 0.58x |
| 5 | SYRUP/USD | 67.302 | 0.07513 | -0.48% | 0.59x |
| 6 | LINK/USD | 65.363 | 9.34328 | +0.16% | 0.78x |
| 7 | ADA/USD | 65.302 | 0.150295 | +0.06% | 3.10x |
| 8 | HYPE/USD | 64.058 | 68.92 | +0.31% | 0.18x |
| 9 | SUI/USD | 63.573 | 0.6781 | +0.13% | 3.95x |
| 10 | TRUMP/USD | 62.470 | 0.7781 | +0.09% | 2.45x |
| 11 | XRP/USD | 62.467 | 0.95222 | +0.11% | 0.79x |
| 12 | BNB/USD | 47.753 | 563.13 | +0.20% | 1.11x |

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

- Persisted scans: 2563; predictions: 22952; observations: 1553374.
- Matured sampled outcomes across 1/6/24/48h: 60577; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46608196016 · **Generation:** 2563 · **Legacy run:** 46608196016
**Main quote time:** 2026-12-01T08:37:22.000477+00:00 · **Legacy report time:** 2026-12-01T08:38:22.964851+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.150295 | 80.59 | +0.06% | 3.10x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6781 | 79.24 | +0.13% | 3.95x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7781 | 77.46 | +0.09% | 2.45x | STRONG 89/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 3.2529 | 70.61 | -0.14% | 0.15x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 60785.2 | 66.57 | +0.21% | 0.58x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | PUMP/USD | 0.002911 | 66.54 | -0.03% | 0.04x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD | 1700.43 | 66.34 | +0.08% | 0.54x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 9.34328 | 64.03 | +0.16% | 0.78x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.95222 | 60.90 | +0.11% | 0.79x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | SYRUP/USD | 0.07513 | 60.85 | -0.48% | 0.59x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 11 | HYPE/USD | 68.92 | 57.41 | +0.31% | 0.18x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 563.13 | 49.89 | +0.20% | 1.11x | MODERATE 50/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.150203 | 80.12 | +0.06% | 3.10x | 8142 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7745 | 78.74 | +0.09% | 2.45x | 6015 | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6781 | 73.41 | +0.13% | 3.95x | 7016 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, SUI/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
