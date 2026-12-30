# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:50:06.631382+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52648415770
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99e50d564a99a7e86a421bd769017f6fbaf12e2f (atomic ledger/results publication)
**Ledger generation:** 5874 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3556 | 76.463 | 75.609 | +3.34% | +1.21% | 0.48x | 5.5 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | TAO/USD | 179.9694 | 67.637 | 63.228 | +1.60% | +0.77% | 1.05x | 5.9 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CC/USD | 0.09168 | 64.797 | 65.826 | +2.34% | +0.49% | 0.65x | 1.1 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04152 | 61.452 | 53.475 | +1.74% | +1.24% | 1.18x | 9.6 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 36.084 | 60.664 | 59.141 | +1.21% | +1.11% | 0.60x | 8.6 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | UNI/USD | 4.5502 | 59.593 | 51.075 | +0.82% | +0.07% | 1.81x | 6.8 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.123083 | 54.303 | 39.271 | +0.38% | +0.01% | 4.74x | 7.0 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003329 | 53.362 | 50.181 | +1.59% | +0.33% | 1.15x | 6.0 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZEC/USD | 870.03 | 53.013 | 57.994 | +0.60% | +0.46% | 0.27x | 2.4 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 398.57 | 49.721 | 44.869 | +0.61% | +0.32% | 1.33x | 8.0 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 11 | GEN/USD | 0.03018 | 48.255 | 32.588 | +0.30% | +3.78% | 0.68x | 10.0 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.4154 | 46.416 | 41.464 | +1.05% | +1.00% | 1.00x | 6.4 | 2026-12-30T00:49:59.750177+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 75.609 | 2.3556 | +1.21% | 0.48x |
| 2 | CC/USD | 65.826 | 0.09168 | +0.49% | 0.65x |
| 3 | TAO/USD | 63.228 | 179.9694 | +0.77% | 1.05x |
| 4 | VVV/USD | 59.141 | 36.084 | +1.11% | 0.60x |
| 5 | ZEC/USD | 57.994 | 870.03 | +0.46% | 0.27x |
| 6 | NIGHT/USD | 53.475 | 0.04152 | +1.24% | 1.18x |
| 7 | UNI/USD | 51.075 | 4.5502 | +0.07% | 1.81x |
| 8 | PENGU/USD | 50.181 | 0.003329 | +0.33% | 1.15x |
| 9 | XMR/USD | 44.869 | 398.57 | +0.32% | 1.33x |
| 10 | PEARL/USD | 41.464 | 1.4154 | +1.00% | 1.00x |
| 11 | ADA/USD | 39.271 | 0.123083 | +0.01% | 4.74x |
| 12 | GEN/USD | 32.588 | 0.03018 | +3.78% | 0.68x |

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

- Persisted scans: 5874; predictions: 56522; observations: 3547359.
- Matured sampled outcomes across 1/6/24/48h: 172235; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52648415770 · **Generation:** 5874 · **Legacy run:** 52648415770
**Main quote time:** 2026-12-30T00:50:06.631382+00:00 · **Legacy report time:** 2026-12-30T00:50:51.801534+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.3556 | 76.46 | +1.21% | 0.48x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 2 | TAO/USD ⭐ | 179.9694 | 67.64 | +0.77% | 1.05x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | CC/USD | 0.09168 | 64.80 | +0.49% | 0.65x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04152 | 61.45 | +1.24% | 1.18x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 36.084 | 60.66 | +1.11% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | UNI/USD ⭐ | 4.5502 | 59.59 | +0.07% | 1.81x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.123083 | 54.30 | +0.01% | 4.74x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | PENGU/USD ⭐ | 0.003329 | 53.36 | +0.33% | 1.15x | STRONG 72/100 | HIGH 62/100 | Watch |
| 9 | ZEC/USD | 870.03 | 53.01 | +0.46% | 0.27x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD ⭐ | 398.57 | 49.72 | +0.32% | 1.33x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | GEN/USD | 0.03018 | 48.25 | +3.78% | 0.68x | MODERATE 54/100 | EXTREME 85/100 | Do nothing |
| 12 | PEARL/USD | 1.4154 | 46.42 | +1.00% | 1.00x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04162 | 65.32 | +1.24% | 1.18x | 25286 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | TAO/USD ⭐ | 179.9159 | 62.86 | +0.29% | 2.54x | 8685 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.05935 | 56.70 | +1.23% | 4.04x | 10112 | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 64.95 | 55.02 | +0.09% | 2.44x | 19025 | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 59.42 | 52.22 | +0.08% | 1.23x | 26894 | MODERATE 51/100 | HIGH 62/100 | Watch |
| 6 | PENGU/USD ⭐ | 0.003325 | 51.39 | +0.33% | 1.15x | 8067 | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | UNI/USD ⭐ | 4.5502 | 50.15 | +0.07% | 1.81x | 6435 | STRONG 70/100 | HIGH 55/100 | Watch |
| 8 | PONS/USD | 0.1241 | 46.93 | +0.41% | 1.36x | 2765 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 9 | XMR/USD ⭐ | 398.57 | 45.83 | +0.32% | 1.33x | 6788 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, NIGHT/USD, UNI/USD, PENGU/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
