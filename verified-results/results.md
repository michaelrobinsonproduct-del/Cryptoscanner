# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T22:06:09.111242+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52014807163
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4aed61bbe09a83093b4d54a46e90d1077b3087ef (atomic ledger/results publication)
**Ledger generation:** 5512 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 182.9693 | 81.042 | 88.993 | +5.32% | -0.77% | 0.59x | 6.5 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.09105 | 54.726 | 50.946 | +2.64% | +0.01% | 1.37x | 8.8 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.108092 | 53.654 | 57.076 | +3.16% | -0.12% | 0.72x | 0.7 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 4 | UNI/USD | 4.5049 | 42.922 | 40.733 | +0.76% | +0.40% | 1.02x | 5.1 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00888 | 42.126 | 42.767 | +3.26% | +0.00% | 0.94x | 22.5 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03804 | 36.590 | 39.110 | +0.63% | +0.40% | 0.55x | 2.6 | 2026-12-26T22:06:05.413568+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 88.993 | 182.9693 | -0.77% | 0.59x |
| 2 | CAP/USD | 57.076 | 0.108092 | -0.12% | 0.72x |
| 3 | CC/USD | 50.946 | 0.09105 | +0.01% | 1.37x |
| 4 | FUN/USD | 42.767 | 0.00888 | +0.00% | 0.94x |
| 5 | UNI/USD | 40.733 | 4.5049 | +0.40% | 1.02x |
| 6 | NIGHT/USD | 39.110 | 0.03804 | +0.40% | 0.55x |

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

- Persisted scans: 5512; predictions: 53284; observations: 3328547.
- Matured sampled outcomes across 1/6/24/48h: 161062; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52014807163 · **Generation:** 5512 · **Legacy run:** 52014807163
**Main quote time:** 2026-12-26T22:06:09.111242+00:00 · **Legacy report time:** 2026-12-26T22:06:35.275860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 182.9693 | 81.04 | -0.77% | 0.59x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD | 0.09105 | 54.73 | +0.01% | 1.37x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.108092 | 53.65 | -0.12% | 0.72x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 4 | UNI/USD ⭐ | 4.5049 | 42.92 | +0.40% | 1.02x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | FUN/USD | 0.00888 | 42.13 | +0.00% | 0.94x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 6 | NIGHT/USD | 0.03804 | 36.59 | +0.40% | 0.55x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.5062 | 40.55 | +0.40% | 1.02x | 3500 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
