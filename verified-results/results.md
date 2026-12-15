# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:28:33.172032+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49562435799
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c66116705936d8a8ab59a93d397eda9564e44220 (atomic ledger/results publication)
**Ledger generation:** 4255 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09676 | 103.781 | 95.199 | +6.33% | -0.26% | 1.99x | 8.2 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 116 | 85.896 | 71.543 | +4.33% | -0.13% | 4.72x | 12.1 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TAO/USD | 147.6487 | 77.556 | 66.360 | +2.30% | -0.24% | 2.24x | 9.4 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.134533 | 76.403 | 62.154 | +4.75% | +0.30% | 2.28x | 20.6 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 6.96154 | 74.725 | 59.766 | +1.04% | -0.01% | 2.87x | 5.0 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CC/USD | 0.07442 | 72.681 | 77.748 | +6.39% | -0.39% | 0.69x | 10.7 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | AAVE/USD | 87.61 | 71.096 | 55.525 | +1.21% | +0.11% | 11.38x | 3.4 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1456 | 68.911 | 72.611 | +8.58% | -0.81% | 1.04x | 6.9 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03566 | 68.705 | 73.532 | +3.63% | -0.53% | 0.78x | 2.8 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1388.93 | 62.159 | 57.681 | +0.39% | -0.32% | 1.61x | 0.1 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.121059 | 62.034 | 64.183 | +2.85% | -0.39% | 0.98x | 6.6 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | MON/USD | 0.00757 | 59.888 | 63.106 | +4.13% | -0.13% | 0.74x | 13.2 | 2026-12-15T14:28:26.909960+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.199 | 0.09676 | -0.26% | 1.99x |
| 2 | CC/USD | 77.748 | 0.07442 | -0.39% | 0.69x |
| 3 | NIGHT/USD | 73.532 | 0.03566 | -0.53% | 0.78x |
| 4 | PONS/USD | 72.611 | 0.1456 | -0.81% | 1.04x |
| 5 | QNT/USD | 71.543 | 116 | -0.13% | 4.72x |
| 6 | TAO/USD | 66.360 | 147.6487 | -0.24% | 2.24x |
| 7 | ADA/USD | 64.183 | 0.121059 | -0.39% | 0.98x |
| 8 | MON/USD | 63.106 | 0.00757 | -0.13% | 0.74x |
| 9 | CAP/USD | 62.154 | 0.134533 | +0.30% | 2.28x |
| 10 | LINK/USD | 59.766 | 6.96154 | -0.01% | 2.87x |
| 11 | ETH/USD | 57.681 | 1388.93 | -0.32% | 1.61x |
| 12 | AAVE/USD | 55.525 | 87.61 | +0.11% | 11.38x |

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

- Persisted scans: 4255; predictions: 40972; observations: 2573501.
- Matured sampled outcomes across 1/6/24/48h: 121745; gap abstentions: 37565. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49562435799 · **Generation:** 4255 · **Legacy run:** 49562435799
**Main quote time:** 2026-12-15T14:28:33.172032+00:00 · **Legacy report time:** 2026-12-15T14:29:04.144709+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09676 | 103.78 | -0.26% | 1.99x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 116 | 85.90 | -0.13% | 4.72x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | TAO/USD | 147.6487 | 77.56 | -0.24% | 2.24x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD ⭐ | 0.134533 | 76.40 | +0.30% | 2.28x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 5 | LINK/USD | 6.96154 | 74.72 | -0.01% | 2.87x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | CC/USD | 0.07442 | 72.68 | -0.39% | 0.69x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 7 | AAVE/USD | 87.61 | 71.10 | +0.11% | 11.38x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | PONS/USD | 0.1456 | 68.91 | -0.81% | 1.04x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |
| 9 | NIGHT/USD | 0.03566 | 68.70 | -0.53% | 0.78x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1388.93 | 62.16 | -0.32% | 1.61x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.121059 | 62.03 | -0.39% | 0.98x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | MON/USD | 0.00757 | 59.89 | -0.13% | 0.74x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.134613 | 86.59 | +0.30% | 2.28x | 10348 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD | 0.08559 | 79.47 | +1.42% | 1.60x | 2928 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
