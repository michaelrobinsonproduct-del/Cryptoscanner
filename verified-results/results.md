# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T01:01:01.660486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51873833130
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cbf6feb8f9ccb3c379888b8da900c6766fe769c1 (atomic ledger/results publication)
**Ledger generation:** 5426 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 175.0173 | 62.892 | 48.131 | +0.74% | -0.05% | 5.88x | 6.5 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 815.36 | 62.050 | 56.720 | +0.55% | +0.41% | 1.33x | 4.3 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1314 | 55.497 | 40.877 | +1.15% | -0.08% | 6.67x | 15.2 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.08952 | 52.418 | 43.840 | +0.91% | -0.13% | 1.92x | 5.6 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 5.271 | 48.839 | 33.461 | +0.32% | +0.08% | 4.68x | 5.7 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.70783 | 42.608 | 40.586 | +0.36% | +0.42% | 0.99x | 10.5 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CAP/USD | 0.10677 | 41.531 | 47.493 | +1.90% | +0.63% | 0.09x | 8.4 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03806 | 41.079 | 42.287 | +0.69% | +0.26% | 0.75x | 2.6 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.953e-06 | 40.853 | 40.669 | +0.92% | +0.25% | 0.89x | 5.1 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | STRK/USD | 0.0628 | 37.742 | 38.858 | +0.48% | -0.57% | 1.17x | 12.7 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | ICP/USD | 1.479 | 32.179 | 32.410 | +0.34% | -0.13% | 1.04x | 6.8 | 2026-12-26T01:00:55.473805+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 56.720 | 815.36 | +0.41% | 1.33x |
| 2 | TAO/USD | 48.131 | 175.0173 | -0.05% | 5.88x |
| 3 | CAP/USD | 47.493 | 0.10677 | +0.63% | 0.09x |
| 4 | CC/USD | 43.840 | 0.08952 | -0.13% | 1.92x |
| 5 | NIGHT/USD | 42.287 | 0.03806 | +0.26% | 0.75x |
| 6 | ENA/USD | 40.877 | 0.1314 | -0.08% | 6.67x |
| 7 | PEPE/USD | 40.669 | 3.953e-06 | +0.25% | 0.89x |
| 8 | DGAI/USD | 40.586 | 0.70783 | +0.42% | 0.99x |
| 9 | STRK/USD | 38.858 | 0.0628 | -0.57% | 1.17x |
| 10 | INJ/USD | 33.461 | 5.271 | +0.08% | 4.68x |
| 11 | ICP/USD | 32.410 | 1.479 | -0.13% | 1.04x |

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

- Persisted scans: 5426; predictions: 52765; observations: 3276688.
- Matured sampled outcomes across 1/6/24/48h: 157765; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51873833130 · **Generation:** 5426 · **Legacy run:** 51873833130
**Main quote time:** 2026-12-26T01:01:01.660486+00:00 · **Legacy report time:** 2026-12-26T01:01:23.628144+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 175.0173 | 62.89 | -0.05% | 5.88x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 815.36 | 62.05 | +0.41% | 1.33x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.1314 | 55.50 | -0.08% | 6.67x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 4 | CC/USD | 0.08952 | 52.42 | -0.13% | 1.92x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 5.271 | 48.84 | +0.08% | 4.68x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 6 | DGAI/USD | 0.70783 | 42.61 | +0.42% | 0.99x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 7 | CAP/USD | 0.10677 | 41.53 | +0.63% | 0.09x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03806 | 41.08 | +0.26% | 0.75x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.953e-06 | 40.85 | +0.25% | 0.89x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | STRK/USD | 0.0628 | 37.74 | -0.57% | 1.17x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | ICP/USD | 1.479 | 32.18 | -0.13% | 1.04x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 815.53 | 52.84 | +0.41% | 1.33x | 31280 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 411.6 | 41.38 | +0.23% | 1.19x | 13080 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
