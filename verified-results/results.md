# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T07:39:50.931157+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48496809756
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d2989c0051d9b8a25447b67e71f7620db2bed51f (atomic ledger/results publication)
**Ledger generation:** 3648 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 152.775 | 78.598 | 65.318 | +1.77% | +0.23% | 2.21x | 4.1 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DOT/USD | 0.551 | 73.036 | 64.167 | +2.32% | +0.44% | 1.67x | 1.8 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TRUST/USD | 0.08009 | 69.368 | 57.032 | +4.15% | +3.68% | 0.39x | 26.3 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | AKE/USD | 0.00057291 | 63.555 | 50.200 | +5.08% | +0.68% | 1.99x | 34.7 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | FET/USD | 0.0887 | 51.044 | 53.491 | +2.07% | +0.79% | 0.36x | 11.3 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 25.303 | 51.019 | 59.083 | +1.80% | -0.53% | 0.46x | 7.9 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | LTC/USD | 36.17 | 50.368 | 57.500 | +0.75% | -0.19% | 0.38x | 5.5 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | STRN/USD | 0.1171 | 50.185 | 54.976 | +2.81% | -0.78% | 0.91x | 27.4 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | SUSHI/USD | 0.1316 | 49.886 | 53.234 | +4.78% | +0.15% | 0.59x | 22.9 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04901 | 42.480 | 38.778 | +0.37% | +0.04% | 1.35x | 6.1 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02484 | 28.060 | 38.633 | +1.10% | -0.20% | 0.04x | 8.1 | 2026-12-10T07:39:42.771679+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 65.318 | 152.775 | +0.23% | 2.21x |
| 2 | DOT/USD | 64.167 | 0.551 | +0.44% | 1.67x |
| 3 | VVV/USD | 59.083 | 25.303 | -0.53% | 0.46x |
| 4 | LTC/USD | 57.500 | 36.17 | -0.19% | 0.38x |
| 5 | TRUST/USD | 57.032 | 0.08009 | +3.68% | 0.39x |
| 6 | STRN/USD | 54.976 | 0.1171 | -0.78% | 0.91x |
| 7 | FET/USD | 53.491 | 0.0887 | +0.79% | 0.36x |
| 8 | SUSHI/USD | 53.234 | 0.1316 | +0.15% | 0.59x |
| 9 | AKE/USD | 50.200 | 0.00057291 | +0.68% | 1.99x |
| 10 | HBAR/USD | 38.778 | 0.04901 | +0.04% | 1.35x |
| 11 | XPL/USD | 38.633 | 0.02484 | -0.20% | 0.04x |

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

- Persisted scans: 3648; predictions: 34325; observations: 2210070.
- Matured sampled outcomes across 1/6/24/48h: 96617; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48496809756 · **Generation:** 3648 · **Legacy run:** 48496809756
**Main quote time:** 2026-12-10T07:39:50.931157+00:00 · **Legacy report time:** 2026-12-10T07:40:23.429118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.775 | 78.60 | +0.23% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.551 | 73.04 | +0.44% | 1.67x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUST/USD | 0.08009 | 69.37 | +3.68% | 0.39x | MODERATE 55/100 | EXTREME 92/100 | Do nothing |
| 4 | AKE/USD | 0.00057291 | 63.55 | +0.68% | 1.99x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 5 | FET/USD | 0.0887 | 51.04 | +0.79% | 0.36x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD | 25.303 | 51.02 | -0.53% | 0.46x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | LTC/USD | 36.17 | 50.37 | -0.19% | 0.38x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | STRN/USD | 0.1171 | 50.19 | -0.78% | 0.91x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | SUSHI/USD | 0.1316 | 49.89 | +0.15% | 0.59x | WEAK 35/100 | EXTREME 94/100 | Do nothing |
| 10 | HBAR/USD | 0.04901 | 42.48 | +0.04% | 1.35x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 11 | XPL/USD | 0.02484 | 28.06 | -0.20% | 0.04x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.551 | 73.79 | +0.29% | 2.01x | 11098 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 152.743 | 67.86 | +0.20% | 2.17x | 9746 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
