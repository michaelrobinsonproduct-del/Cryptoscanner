# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T04:06:06.195881+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49064304328
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a82e8e7e78c82562e718eef02df9ca006b98cba3 (atomic ledger/results publication)
**Ledger generation:** 3968 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 57.64 | 76.658 | 60.876 | +0.96% | +0.16% | 3.35x | 1.7 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4836 | 68.611 | 52.764 | +0.42% | +0.17% | 3.89x | 2.8 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TNSR/USD | 0.01737 | 68.076 | 67.840 | +8.77% | -0.23% | 1.14x | 17.2 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 720.1 | 63.758 | 58.977 | +0.86% | +0.19% | 1.38x | 4.0 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.42 | 59.369 | 65.488 | +1.91% | +0.28% | 0.25x | 3.3 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9228 | 58.136 | 62.515 | +3.60% | +0.42% | 0.35x | 3.1 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78237 | 56.554 | 59.291 | +0.67% | +0.05% | 0.70x | 0.8 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 47920 | 54.403 | 59.656 | +0.67% | -0.16% | 0.55x | 0.0 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1470.63 | 54.250 | 61.267 | +0.90% | -0.05% | 0.32x | 0.1 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04704 | 49.687 | 34.580 | +0.38% | +0.02% | 5.23x | 2.1 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.791 | 45.822 | 46.519 | +1.29% | -0.09% | 0.97x | 1.7 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5801 | 45.046 | 39.160 | +0.29% | -0.28% | 1.73x | 1.7 | 2026-12-13T04:05:58.144649+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TNSR/USD | 67.840 | 0.01737 | -0.23% | 1.14x |
| 2 | HYPE/USD | 65.488 | 60.42 | +0.28% | 0.25x |
| 3 | UNI/USD | 62.515 | 3.9228 | +0.42% | 0.35x |
| 4 | ETH/USD | 61.267 | 1470.63 | -0.05% | 0.32x |
| 5 | SOL/USD | 60.876 | 57.64 | +0.16% | 3.35x |
| 6 | XBT/USD | 59.656 | 47920 | -0.16% | 0.55x |
| 7 | XRP/USD | 59.291 | 0.78237 | +0.05% | 0.70x |
| 8 | ZEC/USD | 58.977 | 720.1 | +0.19% | 1.38x |
| 9 | NEAR/USD | 52.764 | 2.4836 | +0.17% | 3.89x |
| 10 | AVAX/USD | 46.519 | 5.791 | -0.09% | 0.97x |
| 11 | SUI/USD | 39.160 | 0.5801 | -0.28% | 1.73x |
| 12 | HBAR/USD | 34.580 | 0.04704 | +0.02% | 5.23x |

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

- Persisted scans: 3968; predictions: 37844; observations: 2401092.
- Matured sampled outcomes across 1/6/24/48h: 110515; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 896 (sampled only; not a success-rate estimate).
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

**Writer:** 49064304328 · **Generation:** 3968 · **Legacy run:** 49064304328
**Main quote time:** 2026-12-13T04:06:06.195881+00:00 · **Legacy report time:** 2026-12-13T04:06:55.184927+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.64 | 76.66 | +0.16% | 3.35x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4836 | 68.61 | +0.17% | 3.89x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | TNSR/USD | 0.01737 | 68.08 | -0.23% | 1.14x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 4 | ZEC/USD ⭐ | 720.1 | 63.76 | +0.19% | 1.38x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 60.42 | 59.37 | +0.28% | 0.25x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | UNI/USD | 3.9228 | 58.14 | +0.42% | 0.35x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.78237 | 56.55 | +0.05% | 0.70x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 47920 | 54.40 | -0.16% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ETH/USD | 1470.63 | 54.25 | -0.05% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.04704 | 49.69 | +0.02% | 5.23x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | AVAX/USD | 5.791 | 45.82 | -0.09% | 0.97x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | SUI/USD | 0.5801 | 45.05 | -0.28% | 1.73x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.66 | 68.98 | +0.16% | 3.35x | 24531 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4849 | 60.71 | +0.17% | 3.89x | 7991 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 719.83 | 59.47 | +0.19% | 1.38x | 12585 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, NEAR/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
