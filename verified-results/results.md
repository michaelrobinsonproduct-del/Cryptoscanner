# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T00:14:42.955002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48679046257
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcb8daa8e798e42b77a2775c1c20783be71fda8d (atomic ledger/results publication)
**Ledger generation:** 3736 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09728 | 68.783 | 55.084 | +0.75% | +1.53% | 1.61x | 10.3 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AVAX/USD | 5.597 | 54.828 | 39.560 | +0.25% | +0.05% | 4.89x | 5.4 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02366 | 47.206 | 31.995 | +0.51% | +0.04% | 5.20x | 12.7 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 4 | XMR/USD | 345.27 | 43.758 | 43.489 | +0.52% | +0.37% | 0.84x | 18.2 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07525 | 43.462 | 24.378 | +0.56% | +0.96% | 2.43x | 29.3 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XTEN/USD | 0.1698 | 41.233 | 34.389 | +1.13% | +0.42% | 1.48x | 11.8 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04682 | 39.202 | 36.988 | +0.45% | +0.09% | 1.18x | 2.1 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PONS/USD | 0.107 | 36.414 | 31.703 | +1.33% | +0.95% | 1.00x | 18.7 | 2026-12-11T00:14:38.969653+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 55.084 | 0.09728 | +1.53% | 1.61x |
| 2 | XMR/USD | 43.489 | 345.27 | +0.37% | 0.84x |
| 3 | AVAX/USD | 39.560 | 5.597 | +0.05% | 4.89x |
| 4 | HBAR/USD | 36.988 | 0.04682 | +0.09% | 1.18x |
| 5 | XTEN/USD | 34.389 | 0.1698 | +0.42% | 1.48x |
| 6 | XPL/USD | 31.995 | 0.02366 | +0.04% | 5.20x |
| 7 | PONS/USD | 31.703 | 0.107 | +0.95% | 1.00x |
| 8 | TRUST/USD | 24.378 | 0.07525 | +0.96% | 2.43x |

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

- Persisted scans: 3736; predictions: 35097; observations: 2262032.
- Matured sampled outcomes across 1/6/24/48h: 99750; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 654 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48679046257 · **Generation:** 3736 · **Legacy run:** 48679046257
**Main quote time:** 2026-12-11T00:14:42.955002+00:00 · **Legacy report time:** 2026-12-11T00:15:27.284886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09728 | 68.78 | +1.53% | 1.61x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 2 | AVAX/USD ⭐ | 5.597 | 54.83 | +0.05% | 4.89x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XPL/USD | 0.02366 | 47.21 | +0.04% | 5.20x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 4 | XMR/USD | 345.27 | 43.76 | +0.37% | 0.84x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | TRUST/USD | 0.07525 | 43.46 | +0.96% | 2.43x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 6 | XTEN/USD | 0.1698 | 41.23 | +0.42% | 1.48x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.04682 | 39.20 | +0.09% | 1.18x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 8 | PONS/USD | 0.107 | 36.41 | +0.95% | 1.00x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 46986.9 | 57.04 | +0.10% | 1.49x | 135789 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09774 | 56.95 | +1.25% | 1.39x | 13527 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5713 | 51.37 | +0.14% | 2.87x | 4604 | STRONG 71/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.597 | 47.64 | +0.16% | 3.67x | 3193 | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 748.95 | 47.17 | +0.05% | 1.57x | 23640 | MODERATE 59/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.04128 | 46.48 | +0.10% | 1.26x | 30539 | MODERATE 48/100 | HIGH 55/100 | Watch |
| 7 | DOT/USD | 0.5341 | 42.16 | +0.23% | 1.40x | 9426 | MODERATE 66/100 | HIGH 55/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.04678 | 41.28 | +0.28% | 1.10x | 4756 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, AVAX/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
