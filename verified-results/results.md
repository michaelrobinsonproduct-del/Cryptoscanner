# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T07:46:39.798706+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51537895123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0d722b036c2633e43af93ed9d28b9cabecafadcb (atomic ledger/results publication)
**Ledger generation:** 5251 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.325 | 84.026 | 68.062 | +2.85% | +0.19% | 3.44x | 8.1 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78829 | 83.826 | 67.612 | +1.81% | +0.24% | 2.74x | 0.1 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.24 | 80.321 | 65.682 | +1.63% | -0.07% | 8.54x | 1.4 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08211 | 67.135 | 60.785 | +3.94% | +0.50% | 1.38x | 4.9 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0501011 | 62.994 | 59.841 | +0.73% | -0.01% | 1.32x | 0.5 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 170.5163 | 62.308 | 60.945 | +1.04% | -0.06% | 1.17x | 2.6 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 725.09 | 61.859 | 66.141 | +1.88% | -0.20% | 0.67x | 4.0 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.896 | 61.639 | 44.681 | +0.91% | +0.39% | 7.50x | 1.7 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03788 | 61.445 | 67.043 | +3.95% | -0.42% | 0.65x | 5.3 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002886 | 60.545 | 59.343 | +3.37% | +1.26% | 0.49x | 10.4 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 59.65 | 59.559 | 59.959 | +0.83% | -0.18% | 1.05x | 1.7 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1549.68 | 58.997 | 66.442 | +1.65% | +0.03% | 0.24x | 0.2 | 2026-12-24T07:46:31.492556+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 68.062 | 33.325 | +0.19% | 3.44x |
| 2 | XRP/USD | 67.612 | 0.78829 | +0.24% | 2.74x |
| 3 | NIGHT/USD | 67.043 | 0.03788 | -0.42% | 0.65x |
| 4 | ETH/USD | 66.442 | 1549.68 | +0.03% | 0.24x |
| 5 | ZEC/USD | 66.141 | 725.09 | -0.20% | 0.67x |
| 6 | HYPE/USD | 65.682 | 69.24 | -0.07% | 8.54x |
| 7 | TAO/USD | 60.945 | 170.5163 | -0.06% | 1.17x |
| 8 | CC/USD | 60.785 | 0.08211 | +0.50% | 1.38x |
| 9 | SOL/USD | 59.959 | 59.65 | -0.18% | 1.05x |
| 10 | XDG/USD | 59.841 | 0.0501011 | -0.01% | 1.32x |
| 11 | PUMP/USD | 59.343 | 0.002886 | +1.26% | 0.49x |
| 12 | AVAX/USD | 44.681 | 5.896 | +0.39% | 7.50x |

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

- Persisted scans: 5251; predictions: 50754; observations: 3171166.
- Matured sampled outcomes across 1/6/24/48h: 149844; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51537895123 · **Generation:** 5251 · **Legacy run:** 51537895123
**Main quote time:** 2026-12-24T07:46:39.798706+00:00 · **Legacy report time:** 2026-12-24T07:47:35.412492+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.325 | 84.03 | +0.19% | 3.44x | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78829 | 83.83 | +0.24% | 2.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 69.24 | 80.32 | -0.07% | 8.54x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.08211 | 67.14 | +0.50% | 1.38x | STRONG 89/100 | HIGH 60/100 | Watch |
| 5 | XDG/USD | 0.0501011 | 62.99 | -0.01% | 1.32x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 170.5163 | 62.31 | -0.06% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 725.09 | 61.86 | -0.20% | 0.67x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | AVAX/USD | 5.896 | 61.64 | +0.39% | 7.50x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | NIGHT/USD | 0.03788 | 61.44 | -0.42% | 0.65x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | PUMP/USD | 0.002886 | 60.54 | +1.26% | 0.49x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 59.65 | 59.56 | -0.18% | 1.05x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1549.68 | 59.00 | +0.03% | 0.24x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08217 | 89.01 | +0.50% | 1.38x | 5657 | STRONG 100/100 | HIGH 60/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78825 | 81.10 | +0.24% | 2.74x | 21155 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 33.327 | 78.18 | +0.19% | 3.44x | 8957 | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | INJ/USD | 5.149 | 65.46 | +0.86% | 1.43x | 2297 | STRONG 78/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, XRP/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
