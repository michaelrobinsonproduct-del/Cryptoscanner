# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:28:15.083607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46328210165
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1ef048e65c8b8725a18247a814afa6f40c32a15f (atomic ledger/results publication)
**Ledger generation:** 2373 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.483e-06 | 61.394 | 46.681 | +0.35% | -0.06% | 7.25x | 5.7 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 410.34 | 58.543 | 54.589 | +0.64% | +0.15% | 1.32x | 9.8 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 755.07 | 55.972 | 55.034 | +0.62% | -0.10% | 1.14x | 8.6 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | INJ/USD | 6.111 | 54.367 | 39.040 | +0.44% | +0.07% | 3.54x | 3.3 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1209 | 42.700 | 31.016 | +1.09% | -0.66% | 2.89x | 16.6 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | FUN/USD | 0.01133 | 34.354 | 30.553 | +0.35% | -0.09% | 1.42x | 8.8 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | WEAK 37/100 | HIGH 66/100 | Watch | WATCH |
| 7 | CRV/USD | 0.17017 | 25.668 | 34.199 | +0.26% | +0.16% | 0.07x | 8.2 | 2026-11-30T00:28:06.634740+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 55.034 | 755.07 | -0.10% | 1.14x |
| 2 | XMR/USD | 54.589 | 410.34 | +0.15% | 1.32x |
| 3 | PEPE/USD | 46.681 | 3.483e-06 | -0.06% | 7.25x |
| 4 | INJ/USD | 39.040 | 6.111 | +0.07% | 3.54x |
| 5 | CRV/USD | 34.199 | 0.17017 | +0.16% | 0.07x |
| 6 | PONS/USD | 31.016 | 0.1209 | -0.66% | 2.89x |
| 7 | FUN/USD | 30.553 | 0.01133 | -0.09% | 1.42x |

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

- Persisted scans: 2373; predictions: 20844; observations: 1437571.
- Matured sampled outcomes across 1/6/24/48h: 53365; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46328210165 · **Generation:** 2373 · **Legacy run:** 46328210165
**Main quote time:** 2026-11-30T00:28:15.083607+00:00 · **Legacy report time:** 2026-11-30T00:29:18.718553+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.483e-06 | 61.39 | -0.06% | 7.25x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 410.34 | 58.54 | +0.15% | 1.32x | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 755.07 | 55.97 | -0.10% | 1.14x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | INJ/USD ⭐ | 6.111 | 54.37 | +0.07% | 3.54x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | PONS/USD | 0.1209 | 42.70 | -0.66% | 2.89x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 6 | FUN/USD | 0.01133 | 34.35 | -0.09% | 1.42x | WEAK 37/100 | HIGH 66/100 | Watch |
| 7 | CRV/USD | 0.17017 | 25.67 | +0.16% | 0.07x | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 410.08 | 45.99 | +0.15% | 1.32x | 11067 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 2 | INJ/USD ⭐ | 6.105 | 44.04 | +0.07% | 3.54x | 5112 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
