# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T11:41:18.719425+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52102379679
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1d36eedb2ecf28168600eb73f84ecc27d61e9e99 (atomic ledger/results publication)
**Ledger generation:** 5568 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11062 | 91.381 | 70.161 | +4.20% | +1.24% | 47.00x | 5.4 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 42.48 | 62.633 | 48.339 | +0.71% | -0.14% | 3.28x | 2.4 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06306 | 61.186 | 54.225 | +3.36% | -1.61% | 4.21x | 15.9 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | SOL/USD | 60.27 | 60.835 | 58.259 | +0.58% | -0.07% | 1.29x | 1.7 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49763.3 | 56.804 | 61.596 | +0.94% | +0.13% | 0.45x | 0.0 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1591.4 | 54.365 | 60.859 | +0.84% | -0.08% | 0.39x | 0.1 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.5743 | 51.965 | 45.072 | +0.72% | -0.17% | 1.78x | 3.5 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6322 | 50.200 | 51.725 | +1.94% | -0.26% | 0.98x | 6.5 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03901 | 44.472 | 50.318 | +1.75% | -0.20% | 0.52x | 2.6 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.09082 | 36.380 | 34.175 | +0.60% | +0.17% | 1.14x | 7.7 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | LINK/USD | 7.8628 | 32.800 | 39.685 | +0.60% | -0.01% | 0.32x | 1.9 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.287138 | 32.566 | 35.910 | +0.50% | -0.03% | 0.68x | 1.6 | 2026-12-27T11:41:10.072284+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 70.161 | 0.11062 | +1.24% | 47.00x |
| 2 | XBT/USD | 61.596 | 49763.3 | +0.13% | 0.45x |
| 3 | ETH/USD | 60.859 | 1591.4 | -0.08% | 0.39x |
| 4 | SOL/USD | 58.259 | 60.27 | -0.07% | 1.29x |
| 5 | STRK/USD | 54.225 | 0.06306 | -1.61% | 4.21x |
| 6 | UNI/USD | 51.725 | 4.6322 | -0.26% | 0.98x |
| 7 | NIGHT/USD | 50.318 | 0.03901 | -0.20% | 0.52x |
| 8 | LTC/USD | 48.339 | 42.48 | -0.14% | 3.28x |
| 9 | SUI/USD | 45.072 | 0.5743 | -0.17% | 1.78x |
| 10 | LINK/USD | 39.685 | 7.8628 | -0.01% | 0.32x |
| 11 | TRX/USD | 35.910 | 0.287138 | -0.03% | 0.68x |
| 12 | CC/USD | 34.175 | 0.09082 | +0.17% | 1.14x |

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

- Persisted scans: 5568; predictions: 53692; observations: 3362367.
- Matured sampled outcomes across 1/6/24/48h: 162728; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52102379679 · **Generation:** 5568 · **Legacy run:** 52102379679
**Main quote time:** 2026-12-27T11:41:18.719425+00:00 · **Legacy report time:** 2026-12-27T11:41:45.778307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11062 | 91.38 | +1.24% | 47.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 42.48 | 62.63 | -0.14% | 3.28x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.06306 | 61.19 | -1.61% | 4.21x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | SOL/USD | 60.27 | 60.83 | -0.07% | 1.29x | WEAK 40/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49763.3 | 56.80 | +0.13% | 0.45x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1591.4 | 54.36 | -0.08% | 0.39x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SUI/USD | 0.5743 | 51.96 | -0.17% | 1.78x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 4.6322 | 50.20 | -0.26% | 0.98x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 9 | NIGHT/USD | 0.03901 | 44.47 | -0.20% | 0.52x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.09082 | 36.38 | +0.17% | 1.14x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | LINK/USD | 7.8628 | 32.80 | -0.01% | 0.32x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TRX/USD | 0.287138 | 32.57 | -0.03% | 0.68x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11063 | 97.58 | +1.24% | 47.00x | 4943 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.6992 | 50.73 | +0.14% | 1.15x | 36954 | MODERATE 50/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
