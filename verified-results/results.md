# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:43:45.671707+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48253853965
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2de828a1ad685a5385658621539db4a58e04b971 (atomic ledger/results publication)
**Ledger generation:** 3516 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.08813 | 77.847 | 67.838 | +11.25% | +1.63% | 1.19x | 27.2 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.61 | 65.575 | 68.573 | +2.17% | +0.55% | 0.43x | 3.3 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 48306.8 | 63.115 | 69.983 | +2.14% | -0.10% | 0.36x | 0.0 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07925 | 61.150 | 63.825 | +5.69% | +0.99% | 0.24x | 15.1 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | SOL/USD | 60.36 | 55.823 | 62.148 | +1.14% | -0.23% | 0.48x | 1.7 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XMR/USD | 349.16 | 55.711 | 57.841 | +0.67% | -0.11% | 0.84x | 3.7 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.79903 | 54.913 | 64.277 | +1.33% | -0.20% | 0.16x | 0.1 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1439.02 | 54.199 | 59.797 | +0.74% | -0.02% | 0.45x | 0.8 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3746.2 | 50.211 | 34.516 | +0.41% | +0.14% | 2.69x | 0.3 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ZEC/USD | 773.39 | 50.197 | 56.206 | +0.48% | -0.46% | 0.63x | 4.3 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.128419 | 49.789 | 54.138 | +0.70% | -0.37% | 0.75x | 6.1 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | BNB/USD | 450.3 | 44.783 | 42.355 | +0.98% | -0.34% | 1.41x | 2.2 | 2026-12-09T07:43:38.924575+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 69.983 | 48306.8 | -0.10% | 0.36x |
| 2 | HYPE/USD | 68.573 | 60.61 | +0.55% | 0.43x |
| 3 | USELESS/USD | 67.838 | 0.08813 | +1.63% | 1.19x |
| 4 | XRP/USD | 64.277 | 0.79903 | -0.20% | 0.16x |
| 5 | SYRUP/USD | 63.825 | 0.07925 | +0.99% | 0.24x |
| 6 | SOL/USD | 62.148 | 60.36 | -0.23% | 0.48x |
| 7 | ETH/USD | 59.797 | 1439.02 | -0.02% | 0.45x |
| 8 | XMR/USD | 57.841 | 349.16 | -0.11% | 0.84x |
| 9 | ZEC/USD | 56.206 | 773.39 | -0.46% | 0.63x |
| 10 | ADA/USD | 54.138 | 0.128419 | -0.37% | 0.75x |
| 11 | BNB/USD | 42.355 | 450.3 | -0.34% | 1.41x |
| 12 | XAUT/USD | 34.516 | 3746.2 | +0.14% | 2.69x |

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

- Persisted scans: 3516; predictions: 32920; observations: 2131219.
- Matured sampled outcomes across 1/6/24/48h: 93058; gap abstentions: 35653. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48253853965 · **Generation:** 3516 · **Legacy run:** 48253853965
**Main quote time:** 2026-12-09T07:43:45.671707+00:00 · **Legacy report time:** 2026-12-09T07:44:15.282361+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.08813 | 77.85 | +1.63% | 1.19x | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 2 | HYPE/USD | 60.61 | 65.58 | +0.55% | 0.43x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD | 48306.8 | 63.12 | -0.10% | 0.36x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 4 | SYRUP/USD | 0.07925 | 61.15 | +0.99% | 0.24x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 5 | SOL/USD | 60.36 | 55.82 | -0.23% | 0.48x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XMR/USD | 349.16 | 55.71 | -0.11% | 0.84x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | XRP/USD | 0.79903 | 54.91 | -0.20% | 0.16x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1439.02 | 54.20 | -0.02% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XAUT/USD | 3746.2 | 50.21 | +0.14% | 2.69x | STRONG 70/100 | HIGH 60/100 | Watch |
| 10 | ZEC/USD | 773.39 | 50.20 | -0.46% | 0.63x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.128419 | 49.79 | -0.37% | 0.75x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 12 | BNB/USD | 450.3 | 44.78 | -0.34% | 1.41x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.08813 | 79.47 | +1.63% | 1.19x | 2637 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 2 | PONS/USD | 0.1207 | 73.42 | +0.67% | 2.04x | 2220 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
