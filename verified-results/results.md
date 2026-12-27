# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T21:42:40.994382+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52174893606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 200931868d9dab67df369a0927ae0b69d846ea0d (atomic ledger/results publication)
**Ledger generation:** 5609 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03938 | 81.680 | 62.465 | +2.71% | +0.84% | 2.59x | 2.5 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003385 | 80.272 | 78.499 | +8.18% | +0.39% | 0.98x | 8.9 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XMR/USD | 401.89 | 77.840 | 74.629 | +3.28% | -0.43% | 1.54x | 6.7 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72279 | 67.697 | 65.914 | +4.89% | +0.06% | 1.15x | 23.1 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SOL/USD | 60.18 | 60.773 | 57.206 | +0.43% | +0.07% | 1.32x | 1.7 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.71 | 57.059 | 55.012 | +0.32% | +0.04% | 1.18x | 1.4 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1582.19 | 55.137 | 56.774 | +0.26% | +0.03% | 0.82x | 0.1 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 49521.4 | 54.948 | 58.161 | +0.45% | +0.10% | 0.63x | 0.0 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5673 | 50.388 | 42.456 | +0.51% | -0.19% | 1.89x | 7.0 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | GRASS/USD | 0.315 | 35.751 | 39.729 | +2.14% | +0.38% | 0.41x | 12.7 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.0443 | 25.267 | 32.464 | +0.45% | +0.09% | 0.24x | 4.5 | 2026-12-27T21:42:33.108914+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.499 | 0.003385 | +0.39% | 0.98x |
| 2 | XMR/USD | 74.629 | 401.89 | -0.43% | 1.54x |
| 3 | DGAI/USD | 65.914 | 0.72279 | +0.06% | 1.15x |
| 4 | NIGHT/USD | 62.465 | 0.03938 | +0.84% | 2.59x |
| 5 | XBT/USD | 58.161 | 49521.4 | +0.10% | 0.63x |
| 6 | SOL/USD | 57.206 | 60.18 | +0.07% | 1.32x |
| 7 | ETH/USD | 56.774 | 1582.19 | +0.03% | 0.82x |
| 8 | HYPE/USD | 55.012 | 69.71 | +0.04% | 1.18x |
| 9 | UNI/USD | 42.456 | 4.5673 | -0.19% | 1.89x |
| 10 | GRASS/USD | 39.729 | 0.315 | +0.38% | 0.41x |
| 11 | SKY/USD | 32.464 | 0.0443 | +0.09% | 0.24x |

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

- Persisted scans: 5609; predictions: 54177; observations: 3387131.
- Matured sampled outcomes across 1/6/24/48h: 164382; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52174893606 · **Generation:** 5609 · **Legacy run:** 52174893606
**Main quote time:** 2026-12-27T21:42:40.994382+00:00 · **Legacy report time:** 2026-12-27T21:43:15.141087+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03938 | 81.68 | +0.84% | 2.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.003385 | 80.27 | +0.39% | 0.98x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD | 401.89 | 77.84 | -0.43% | 1.54x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.72279 | 67.70 | +0.06% | 1.15x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 5 | SOL/USD ⭐ | 60.18 | 60.77 | +0.07% | 1.32x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 69.71 | 57.06 | +0.04% | 1.18x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1582.19 | 55.14 | +0.03% | 0.82x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 49521.4 | 54.95 | +0.10% | 0.63x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 4.5673 | 50.39 | -0.19% | 1.89x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | GRASS/USD | 0.315 | 35.75 | +0.38% | 0.41x | WEAK 43/100 | EXTREME 88/100 | Do nothing |
| 11 | SKY/USD | 0.0443 | 25.27 | +0.09% | 0.24x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03937 | 81.87 | +0.84% | 2.59x | 29432 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.72213 | 78.72 | +0.06% | 1.15x | 39166 | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 60.17 | 55.18 | +0.07% | 1.32x | 23345 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, DGAI/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
