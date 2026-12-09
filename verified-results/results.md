# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:53:45.529503+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48255290213
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 02af644c1e1dbc816604928be9ce117170ce7439 (atomic ledger/results publication)
**Ledger generation:** 3517 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.08801 | 75.441 | 68.376 | +11.10% | +0.94% | 1.24x | 26.1 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.79 | 68.870 | 70.701 | +2.48% | +0.79% | 0.42x | 3.3 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1195 | 64.909 | 63.717 | +10.55% | -0.92% | 1.58x | 25.1 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | SYRUP/USD | 0.08025 | 62.606 | 62.185 | +7.03% | +1.12% | 0.48x | 28.8 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | XBT/USD | 48281.5 | 62.521 | 69.609 | +2.09% | +0.14% | 0.22x | 0.0 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | APE/USD | 0.04227 | 56.987 | 58.977 | +4.97% | -0.68% | 1.14x | 16.6 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.79783 | 54.775 | 62.710 | +1.18% | +0.16% | 0.13x | 1.1 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1439.18 | 53.961 | 60.258 | +0.76% | +0.16% | 0.29x | 0.1 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.32 | 53.642 | 61.678 | +1.07% | +0.00% | 0.20x | 1.7 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 349.07 | 51.988 | 57.657 | +0.65% | -0.20% | 0.53x | 3.7 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.128552 | 48.358 | 56.341 | +0.81% | -0.09% | 0.25x | 3.1 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 773.27 | 46.716 | 55.578 | +0.46% | -0.35% | 0.29x | 5.3 | 2026-12-09T07:53:36.902931+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 70.701 | 60.79 | +0.79% | 0.42x |
| 2 | XBT/USD | 69.609 | 48281.5 | +0.14% | 0.22x |
| 3 | USELESS/USD | 68.376 | 0.08801 | +0.94% | 1.24x |
| 4 | PONS/USD | 63.717 | 0.1195 | -0.92% | 1.58x |
| 5 | XRP/USD | 62.710 | 0.79783 | +0.16% | 0.13x |
| 6 | SYRUP/USD | 62.185 | 0.08025 | +1.12% | 0.48x |
| 7 | SOL/USD | 61.678 | 60.32 | +0.00% | 0.20x |
| 8 | ETH/USD | 60.258 | 1439.18 | +0.16% | 0.29x |
| 9 | APE/USD | 58.977 | 0.04227 | -0.68% | 1.14x |
| 10 | XMR/USD | 57.657 | 349.07 | -0.20% | 0.53x |
| 11 | ADA/USD | 56.341 | 0.128552 | -0.09% | 0.25x |
| 12 | ZEC/USD | 55.578 | 773.27 | -0.35% | 0.29x |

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

- Persisted scans: 3517; predictions: 32932; observations: 2131814.
- Matured sampled outcomes across 1/6/24/48h: 93072; gap abstentions: 35665. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48255290213 · **Generation:** 3517 · **Legacy run:** 48255290213
**Main quote time:** 2026-12-09T07:53:45.529503+00:00 · **Legacy report time:** 2026-12-09T07:54:11.115075+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.08801 | 75.44 | +0.94% | 1.24x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | HYPE/USD | 60.79 | 68.87 | +0.79% | 0.42x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | PONS/USD | 0.1195 | 64.91 | -0.92% | 1.58x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 4 | SYRUP/USD | 0.08025 | 62.61 | +1.12% | 0.48x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 5 | XBT/USD | 48281.5 | 62.52 | +0.14% | 0.22x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | APE/USD | 0.04227 | 56.99 | -0.68% | 1.14x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | XRP/USD | 0.79783 | 54.77 | +0.16% | 0.13x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1439.18 | 53.96 | +0.16% | 0.29x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.32 | 53.64 | +0.00% | 0.20x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 349.07 | 51.99 | -0.20% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.128552 | 48.36 | -0.09% | 0.25x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ZEC/USD | 773.27 | 46.72 | -0.35% | 0.29x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.08801 | 77.59 | +0.94% | 1.24x | 2639 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
