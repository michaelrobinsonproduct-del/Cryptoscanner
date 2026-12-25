# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T17:11:19.531079+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51819011064
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 65d7d4325713f1e472293598ff4ef6183b231864 (atomic ledger/results publication)
**Ledger generation:** 5396 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.106769 | 92.295 | 65.663 | +11.39% | +2.33% | 2.60x | 33.6 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | BAT/USD | 0.06802 | 78.006 | 69.776 | +8.61% | -0.13% | 1.89x | 17.7 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70713 | 75.618 | 76.386 | +7.43% | +0.03% | 0.91x | 24.8 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03803 | 75.118 | 70.294 | +4.74% | +0.34% | 1.31x | 2.6 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CC/USD | 0.08641 | 71.122 | 71.515 | +4.74% | +0.55% | 0.69x | 1.2 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 394.73 | 70.065 | 66.029 | +2.75% | -0.07% | 1.44x | 16.5 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 7 | XBT/USD | 49490.2 | 69.034 | 59.362 | +0.62% | +0.22% | 1.86x | 0.0 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1574.34 | 63.959 | 60.741 | +0.89% | +0.07% | 1.28x | 1.0 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5627 | 49.815 | 40.338 | +0.66% | +0.11% | 1.89x | 1.8 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 10 | BNB/USD | 466.54 | 45.752 | 39.737 | +0.68% | +0.14% | 1.53x | 1.1 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.5119 | 40.050 | 52.809 | +3.06% | -1.30% | 0.37x | 7.8 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | TAO/USD | 169.2069 | 35.100 | 43.160 | +0.35% | -0.01% | 0.20x | 5.1 | 2026-12-25T17:11:13.100027+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 76.386 | 0.70713 | +0.03% | 0.91x |
| 2 | CC/USD | 71.515 | 0.08641 | +0.55% | 0.69x |
| 3 | NIGHT/USD | 70.294 | 0.03803 | +0.34% | 1.31x |
| 4 | BAT/USD | 69.776 | 0.06802 | -0.13% | 1.89x |
| 5 | XMR/USD | 66.029 | 394.73 | -0.07% | 1.44x |
| 6 | CAP/USD | 65.663 | 0.106769 | +2.33% | 2.60x |
| 7 | ETH/USD | 60.741 | 1574.34 | +0.07% | 1.28x |
| 8 | XBT/USD | 59.362 | 49490.2 | +0.22% | 1.86x |
| 9 | ANTS/USD | 52.809 | 0.5119 | -1.30% | 0.37x |
| 10 | TAO/USD | 43.160 | 169.2069 | -0.01% | 0.20x |
| 11 | DOT/USD | 40.338 | 0.5627 | +0.11% | 1.89x |
| 12 | BNB/USD | 39.737 | 466.54 | +0.14% | 1.53x |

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

- Persisted scans: 5396; predictions: 52439; observations: 3258598.
- Matured sampled outcomes across 1/6/24/48h: 156276; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51819011064 · **Generation:** 5396 · **Legacy run:** 51819011064
**Main quote time:** 2026-12-25T17:11:19.531079+00:00 · **Legacy report time:** 2026-12-25T17:11:46.776079+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.106769 | 92.30 | +2.33% | 2.60x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | BAT/USD | 0.06802 | 78.01 | -0.13% | 1.89x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 3 | DGAI/USD | 0.70713 | 75.62 | +0.03% | 0.91x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03803 | 75.12 | +0.34% | 1.31x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | CC/USD | 0.08641 | 71.12 | +0.55% | 0.69x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 394.73 | 70.07 | -0.07% | 1.44x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 7 | XBT/USD ⭐ | 49490.2 | 69.03 | +0.22% | 1.86x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1574.34 | 63.96 | +0.07% | 1.28x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | DOT/USD | 0.5627 | 49.82 | +0.11% | 1.89x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 10 | BNB/USD ⭐ | 466.54 | 45.75 | +0.14% | 1.53x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 11 | ANTS/USD | 0.5119 | 40.05 | -1.30% | 0.37x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 12 | TAO/USD | 169.2069 | 35.10 | -0.01% | 0.20x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.106419 | 87.84 | +2.33% | 2.60x | 9170 | STRONG 94/100 | VERY_HIGH 77/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03803 | 87.08 | +0.34% | 1.31x | 14686 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 49495.3 | 63.67 | +0.22% | 1.86x | 170953 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1573.37 | 63.20 | +0.07% | 1.28x | 49596 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | BNB/USD ⭐ | 466.43 | 50.28 | +0.14% | 1.53x | 3385 | STRONG 70/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CAP/USD, NIGHT/USD, XBT/USD, ETH/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
