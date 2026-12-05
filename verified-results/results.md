# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T00:20:41.065266+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47452915588
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d7b2bd096a19265dbfefb301dc2a89dce5c407f2 (atomic ledger/results publication)
**Ledger generation:** 3059 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03319 | 89.510 | 68.447 | +3.43% | +2.19% | 2.01x | 21.1 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04165 | 88.817 | 52.989 | +4.12% | +4.17% | 2.73x | 19.3 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZRO/USD | 0.729 | 76.669 | 63.305 | +3.85% | +3.98% | 0.35x | 13.8 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 63/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | BIGTIME/USD | 0.004617 | 58.889 | 39.712 | +4.20% | +3.00% | 1.42x | 43.4 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ETH/USD | 1416.77 | 52.464 | 52.107 | +0.28% | +0.74% | 0.67x | 9.8 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XLM/USD | 0.104485 | 50.642 | 48.865 | +0.72% | +1.68% | 0.34x | 22.3 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | BNB/USD | 430.86 | 44.288 | 44.973 | +0.27% | +0.78% | 0.54x | 23.7 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.00221 | 43.618 | 43.588 | +0.36% | +1.46% | 0.27x | 13.6 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | MON/USD | 0.00771 | 39.213 | 37.135 | +0.78% | +1.97% | 0.22x | 13.0 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ASTER/USD | 0.344 | 37.836 | 37.683 | +1.04% | +0.75% | 0.64x | 14.0 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DASH/USD | 28.162 | 34.435 | 33.158 | +0.63% | +1.22% | 0.52x | 25.3 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | KNTQ/USD | 0.19504 | 33.002 | 34.211 | +0.47% | +0.47% | 0.64x | 0.5 | 2026-12-05T00:20:31.785362+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 68.447 | 0.03319 | +2.19% | 2.01x |
| 2 | ZRO/USD | 63.305 | 0.729 | +3.98% | 0.35x |
| 3 | SKY/USD | 52.989 | 0.04165 | +4.17% | 2.73x |
| 4 | ETH/USD | 52.107 | 1416.77 | +0.74% | 0.67x |
| 5 | XLM/USD | 48.865 | 0.104485 | +1.68% | 0.34x |
| 6 | BNB/USD | 44.973 | 430.86 | +0.78% | 0.54x |
| 7 | PUMP/USD | 43.588 | 0.00221 | +1.46% | 0.27x |
| 8 | BIGTIME/USD | 39.712 | 0.004617 | +3.00% | 1.42x |
| 9 | ASTER/USD | 37.683 | 0.344 | +0.75% | 0.64x |
| 10 | MON/USD | 37.135 | 0.00771 | +1.97% | 0.22x |
| 11 | KNTQ/USD | 34.211 | 0.19504 | +0.47% | 0.64x |
| 12 | DASH/USD | 33.158 | 28.162 | +1.22% | 0.52x |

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

- Persisted scans: 3059; predictions: 27761; observations: 1855237.
- Matured sampled outcomes across 1/6/24/48h: 76861; gap abstentions: 30661. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47452915588 · **Generation:** 3059 · **Legacy run:** 47452915588
**Main quote time:** 2026-12-05T00:20:41.065266+00:00 · **Legacy report time:** 2026-12-05T00:21:12.573879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03319 | 89.51 | +2.19% | 2.01x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04165 | 88.82 | +4.17% | 2.73x | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZRO/USD | 0.729 | 76.67 | +3.98% | 0.35x | MODERATE 63/100 | EXTREME 86/100 | Do nothing |
| 4 | BIGTIME/USD ⭐ | 0.004617 | 58.89 | +3.00% | 1.42x | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |
| 5 | ETH/USD | 1416.77 | 52.46 | +0.74% | 0.67x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | XLM/USD | 0.104485 | 50.64 | +1.68% | 0.34x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | BNB/USD | 430.86 | 44.29 | +0.78% | 0.54x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 8 | PUMP/USD | 0.00221 | 43.62 | +1.46% | 0.27x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | MON/USD | 0.00771 | 39.21 | +1.97% | 0.22x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 10 | ASTER/USD | 0.344 | 37.84 | +0.75% | 0.64x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 11 | DASH/USD | 28.162 | 34.44 | +1.22% | 0.52x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 12 | KNTQ/USD | 0.19504 | 33.00 | +0.47% | 0.64x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03322 | 89.87 | +2.19% | 2.01x | 16395 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04158 | 86.56 | +4.17% | 2.73x | 4652 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 3 | BIGTIME/USD ⭐ | 0.004637 | 80.90 | +3.00% | 1.42x | 7195 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** STRK/USD, SKY/USD, BIGTIME/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
