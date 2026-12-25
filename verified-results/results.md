# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T20:11:21.661233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51840748793
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d89ecb8269927ecd3751937badbbd6789cb49ea8 (atomic ledger/results publication)
**Ledger generation:** 5407 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 400.9 | 89.891 | 81.508 | +4.36% | -0.78% | 2.23x | 8.0 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CAP/USD | 0.106454 | 76.306 | 79.925 | +11.06% | +0.01% | 0.63x | 6.1 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CC/USD | 0.08612 | 74.122 | 69.054 | +4.39% | +0.44% | 1.29x | 1.2 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.70963 | 72.599 | 73.892 | +7.81% | -0.14% | 0.94x | 29.5 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.81428 | 68.520 | 57.887 | +0.47% | +0.08% | 2.02x | 0.9 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.12572 | 65.268 | 57.423 | +6.02% | +1.36% | 1.11x | 35.9 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03772 | 64.742 | 64.007 | +3.88% | -0.21% | 1.18x | 2.7 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TAO/USD | 169.2792 | 58.859 | 42.291 | +0.39% | +0.31% | 5.13x | 4.5 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SAPIEN/USD | 0.04681 | 57.842 | 62.841 | +4.74% | +0.54% | 0.23x | 2.1 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ETH/USD | 1575.4 | 55.093 | 61.121 | +0.96% | +0.09% | 0.35x | 1.2 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 119.79 | 50.141 | 34.639 | +0.54% | +0.10% | 4.30x | 8.4 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XBT/USD | 49398 | 49.014 | 58.050 | +0.44% | -0.00% | 0.10x | 0.0 | 2026-12-25T20:11:15.488437+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 81.508 | 400.9 | -0.78% | 2.23x |
| 2 | CAP/USD | 79.925 | 0.106454 | +0.01% | 0.63x |
| 3 | DGAI/USD | 73.892 | 0.70963 | -0.14% | 0.94x |
| 4 | CC/USD | 69.054 | 0.08612 | +0.44% | 1.29x |
| 5 | NIGHT/USD | 64.007 | 0.03772 | -0.21% | 1.18x |
| 6 | SAPIEN/USD | 62.841 | 0.04681 | +0.54% | 0.23x |
| 7 | ETH/USD | 61.121 | 1575.4 | +0.09% | 0.35x |
| 8 | XBT/USD | 58.050 | 49398 | -0.00% | 0.10x |
| 9 | XRP/USD | 57.887 | 0.81428 | +0.08% | 2.02x |
| 10 | USELESS/USD | 57.423 | 0.12572 | +1.36% | 1.11x |
| 11 | TAO/USD | 42.291 | 169.2792 | +0.31% | 5.13x |
| 12 | QNT/USD | 34.639 | 119.79 | +0.10% | 4.30x |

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

- Persisted scans: 5407; predictions: 52558; observations: 3265231.
- Matured sampled outcomes across 1/6/24/48h: 156831; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51840748793 · **Generation:** 5407 · **Legacy run:** 51840748793
**Main quote time:** 2026-12-25T20:11:21.661233+00:00 · **Legacy report time:** 2026-12-25T20:11:52.301215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 400.9 | 89.89 | -0.78% | 2.23x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | CAP/USD | 0.106454 | 76.31 | +0.01% | 0.63x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 3 | CC/USD ⭐ | 0.08612 | 74.12 | +0.44% | 1.29x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.70963 | 72.60 | -0.14% | 0.94x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | XRP/USD ⭐ | 0.81428 | 68.52 | +0.08% | 2.02x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | USELESS/USD ⭐ | 0.12572 | 65.27 | +1.36% | 1.11x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 7 | NIGHT/USD | 0.03772 | 64.74 | -0.21% | 1.18x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | TAO/USD | 169.2792 | 58.86 | +0.31% | 5.13x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | SAPIEN/USD | 0.04681 | 57.84 | +0.54% | 0.23x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 10 | ETH/USD | 1575.4 | 55.09 | +0.09% | 0.35x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 119.79 | 50.14 | +0.10% | 4.30x | STRONG 70/100 | HIGH 60/100 | Watch |
| 12 | XBT/USD | 49398 | 49.01 | -0.00% | 0.10x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08612 | 90.50 | +0.44% | 1.29x | 8504 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.12572 | 75.35 | +1.36% | 1.11x | 2511 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | XRP/USD ⭐ | 0.81387 | 60.43 | +0.08% | 2.02x | 25948 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, XRP/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
