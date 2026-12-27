# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T21:11:21.321638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52171273052
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d1a2f415bbb527e38eefebb0460429310d4529e8 (atomic ledger/results publication)
**Ledger generation:** 5607 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003395 | 78.476 | 79.784 | +8.50% | -0.47% | 1.10x | 5.9 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XMR/USD | 405.36 | 76.577 | 75.964 | +4.18% | +0.86% | 0.63x | 16.5 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 49771.5 | 75.856 | 61.712 | +0.96% | -0.17% | 3.13x | 0.0 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1589.59 | 72.763 | 59.553 | +0.73% | -0.36% | 3.67x | 1.1 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72329 | 68.919 | 69.066 | +4.96% | +0.29% | 0.84x | 17.9 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 60.45 | 62.401 | 60.364 | +0.88% | -0.20% | 1.30x | 1.7 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 70.09 | 60.896 | 56.491 | +0.86% | +0.42% | 1.23x | 1.4 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LTC/USD | 42.31 | 60.847 | 48.082 | +0.31% | +0.26% | 2.15x | 2.4 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04697 | 51.462 | 37.100 | +0.92% | -0.13% | 13.10x | 4.2 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.0394 | 50.147 | 58.502 | +2.76% | -0.50% | 0.42x | 10.2 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6033 | 45.422 | 48.317 | +1.30% | -0.07% | 0.75x | 5.9 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ICP/USD | 1.423 | 36.025 | 29.121 | +0.49% | +0.21% | 1.58x | 14.0 | 2026-12-27T21:11:12.726942+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 79.784 | 0.003395 | -0.47% | 1.10x |
| 2 | XMR/USD | 75.964 | 405.36 | +0.86% | 0.63x |
| 3 | DGAI/USD | 69.066 | 0.72329 | +0.29% | 0.84x |
| 4 | XBT/USD | 61.712 | 49771.5 | -0.17% | 3.13x |
| 5 | SOL/USD | 60.364 | 60.45 | -0.20% | 1.30x |
| 6 | ETH/USD | 59.553 | 1589.59 | -0.36% | 3.67x |
| 7 | NIGHT/USD | 58.502 | 0.0394 | -0.50% | 0.42x |
| 8 | HYPE/USD | 56.491 | 70.09 | +0.42% | 1.23x |
| 9 | UNI/USD | 48.317 | 4.6033 | -0.07% | 0.75x |
| 10 | LTC/USD | 48.082 | 42.31 | +0.26% | 2.15x |
| 11 | HBAR/USD | 37.100 | 0.04697 | -0.13% | 13.10x |
| 12 | ICP/USD | 29.121 | 1.423 | +0.21% | 1.58x |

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

- Persisted scans: 5607; predictions: 54155; observations: 3385923.
- Matured sampled outcomes across 1/6/24/48h: 164314; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52171273052 · **Generation:** 5607 · **Legacy run:** 52171273052
**Main quote time:** 2026-12-27T21:11:21.321638+00:00 · **Legacy report time:** 2026-12-27T21:11:50.149581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003395 | 78.48 | -0.47% | 1.10x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | XMR/USD | 405.36 | 76.58 | +0.86% | 0.63x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 49771.5 | 75.86 | -0.17% | 3.13x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1589.59 | 72.76 | -0.36% | 3.67x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.72329 | 68.92 | +0.29% | 0.84x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 60.45 | 62.40 | -0.20% | 1.30x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD ⭐ | 70.09 | 60.90 | +0.42% | 1.23x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | LTC/USD ⭐ | 42.31 | 60.85 | +0.26% | 2.15x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | HBAR/USD | 0.04697 | 51.46 | -0.13% | 13.10x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | NIGHT/USD | 0.0394 | 50.15 | -0.50% | 0.42x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | UNI/USD | 4.6033 | 45.42 | -0.07% | 0.75x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ICP/USD | 1.423 | 36.02 | +0.21% | 1.58x | MODERATE 58/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.3636 | 75.92 | +0.85% | 1.61x | 2580 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 2 | HYPE/USD ⭐ | 70.08 | 59.21 | +0.42% | 1.23x | 5863 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 42.3 | 51.31 | +0.26% | 2.15x | 9227 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
