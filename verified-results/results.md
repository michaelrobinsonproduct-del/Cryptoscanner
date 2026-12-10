# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T07:09:06.945591+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48492552579
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae558d44c5dbad5338bf28c5255dc5ec1556b776 (atomic ledger/results publication)
**Ledger generation:** 3645 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 153.0126 | 81.411 | 65.273 | +1.92% | +0.23% | 2.96x | 6.4 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 36.29 | 76.760 | 59.848 | +1.09% | +0.53% | 2.43x | 5.5 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.8176 | 73.744 | 57.351 | +0.36% | +0.28% | 2.75x | 0.4 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.6033 | 67.061 | 56.722 | +0.48% | +0.38% | 1.84x | 3.3 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 25.51 | 63.562 | 64.633 | +2.64% | +0.28% | 0.75x | 9.4 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02484 | 61.116 | 41.469 | +1.10% | +0.93% | 8.68x | 4.0 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5535 | 60.984 | 67.043 | +2.79% | +0.56% | 0.11x | 1.8 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | QNT/USD | 121.31 | 57.797 | 40.938 | +0.36% | +0.37% | 6.34x | 5.8 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12337 | 54.004 | 46.099 | +0.35% | +0.13% | 1.73x | 1.4 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04919 | 53.428 | 41.384 | +0.74% | +0.16% | 2.12x | 6.1 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003433 | 52.991 | 46.112 | +2.48% | +0.41% | 1.48x | 8.7 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9464 | 36.600 | 39.277 | +0.26% | +0.70% | 0.38x | 5.1 | 2026-12-10T07:09:00.187354+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DOT/USD | 67.043 | 0.5535 | +0.56% | 0.11x |
| 2 | TAO/USD | 65.273 | 153.0126 | +0.23% | 2.96x |
| 3 | VVV/USD | 64.633 | 25.51 | +0.28% | 0.75x |
| 4 | LTC/USD | 59.848 | 36.29 | +0.53% | 2.43x |
| 5 | XRP/USD | 57.351 | 0.8176 | +0.28% | 2.75x |
| 6 | SUI/USD | 56.722 | 0.6033 | +0.38% | 1.84x |
| 7 | PENGU/USD | 46.112 | 0.003433 | +0.41% | 1.48x |
| 8 | XLM/USD | 46.099 | 0.12337 | +0.13% | 1.73x |
| 9 | XPL/USD | 41.469 | 0.02484 | +0.93% | 8.68x |
| 10 | HBAR/USD | 41.384 | 0.04919 | +0.16% | 2.12x |
| 11 | QNT/USD | 40.938 | 121.31 | +0.37% | 6.34x |
| 12 | UNI/USD | 39.277 | 3.9464 | +0.70% | 0.38x |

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

- Persisted scans: 3645; predictions: 34294; observations: 2208276.
- Matured sampled outcomes across 1/6/24/48h: 96558; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48492552579 · **Generation:** 3645 · **Legacy run:** 48492552579
**Main quote time:** 2026-12-10T07:09:06.945591+00:00 · **Legacy report time:** 2026-12-10T07:09:44.004513+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 153.0126 | 81.41 | +0.23% | 2.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.29 | 76.76 | +0.53% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.8176 | 73.74 | +0.28% | 2.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6033 | 67.06 | +0.38% | 1.84x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD | 25.51 | 63.56 | +0.28% | 0.75x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 6 | XPL/USD | 0.02484 | 61.12 | +0.93% | 8.68x | STRONG 86/100 | HIGH 60/100 | Watch |
| 7 | DOT/USD | 0.5535 | 60.98 | +0.56% | 0.11x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | QNT/USD | 121.31 | 57.80 | +0.37% | 6.34x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | XLM/USD | 0.12337 | 54.00 | +0.13% | 1.73x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 10 | HBAR/USD | 0.04919 | 53.43 | +0.16% | 2.12x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | PENGU/USD ⭐ | 0.003433 | 52.99 | +0.41% | 1.48x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | UNI/USD | 3.9464 | 36.60 | +0.70% | 0.38x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02479 | 80.67 | +1.98% | 4.03x | 3524 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | TAO/USD ⭐ | 153.0126 | 72.66 | +0.23% | 2.96x | 9778 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 36.3 | 67.15 | +0.53% | 2.43x | 14164 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.81774 | 60.97 | +0.28% | 2.75x | 37057 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6033 | 55.68 | +0.38% | 1.84x | 7116 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | PENGU/USD ⭐ | 0.003433 | 53.97 | +0.41% | 1.48x | 2304 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** TAO/USD, LTC/USD, XRP/USD, SUI/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
