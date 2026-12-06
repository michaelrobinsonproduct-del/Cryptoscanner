# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T06:10:55.366898+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47616093148
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7823580061fbf9cb0ed14f1af05ef87b56260f17 (atomic ledger/results publication)
**Ledger generation:** 3206 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 257.6 | 91.698 | 80.376 | +4.07% | -0.22% | 2.24x | 6.2 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1388.6 | 82.345 | 86.967 | +4.57% | +0.27% | 0.40x | 0.1 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DRV/USD | 0.3468 | 77.159 | 64.027 | +5.22% | -0.37% | 6.41x | 18.8 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SOL/USD | 58.77 | 73.637 | 81.629 | +3.93% | -0.07% | 0.23x | 1.7 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BCH/USD | 163.27 | 70.181 | 65.341 | +3.43% | +0.51% | 1.23x | 6.7 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.09e-06 | 69.717 | 68.862 | +2.79% | +0.42% | 0.87x | 3.2 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEAQ/USD | 0.02018 | 66.869 | 73.448 | +6.94% | +0.00% | 0.34x | 5.0 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XBT/USD | 43990.2 | 65.026 | 70.645 | +2.24% | +0.19% | 0.34x | 0.0 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 437.83 | 64.964 | 71.596 | +3.08% | +0.27% | 0.20x | 1.8 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.25724 | 64.768 | 57.895 | +0.98% | +0.07% | 1.65x | 1.5 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0455013 | 63.987 | 70.789 | +2.27% | +0.10% | 0.27x | 0.2 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 146.2519 | 60.988 | 62.385 | +1.47% | -0.23% | 0.98x | 5.9 | 2026-12-06T06:10:47.279714+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.967 | 1388.6 | +0.27% | 0.40x |
| 2 | SOL/USD | 81.629 | 58.77 | -0.07% | 0.23x |
| 3 | XMR/USD | 80.376 | 257.6 | -0.22% | 2.24x |
| 4 | PEAQ/USD | 73.448 | 0.02018 | +0.00% | 0.34x |
| 5 | BNB/USD | 71.596 | 437.83 | +0.27% | 0.20x |
| 6 | XDG/USD | 70.789 | 0.0455013 | +0.10% | 0.27x |
| 7 | XBT/USD | 70.645 | 43990.2 | +0.19% | 0.34x |
| 8 | PEPE/USD | 68.862 | 3.09e-06 | +0.42% | 0.87x |
| 9 | BCH/USD | 65.341 | 163.27 | +0.51% | 1.23x |
| 10 | DRV/USD | 64.027 | 0.3468 | -0.37% | 6.41x |
| 11 | TAO/USD | 62.385 | 146.2519 | -0.23% | 0.98x |
| 12 | TRX/USD | 57.895 | 0.25724 | +0.07% | 1.65x |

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

- Persisted scans: 3206; predictions: 29433; observations: 1944388.
- Matured sampled outcomes across 1/6/24/48h: 82422; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 490 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47616093148 · **Generation:** 3206 · **Legacy run:** 47616093148
**Main quote time:** 2026-12-06T06:10:55.366898+00:00 · **Legacy report time:** 2026-12-06T06:11:26.588568+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 257.6 | 91.70 | -0.22% | 2.24x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1388.6 | 82.34 | +0.27% | 0.40x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 3 | DRV/USD | 0.3468 | 77.16 | -0.37% | 6.41x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | SOL/USD | 58.77 | 73.64 | -0.07% | 0.23x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | BCH/USD ⭐ | 163.27 | 70.18 | +0.51% | 1.23x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | PEPE/USD | 3.09e-06 | 69.72 | +0.42% | 0.87x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | PEAQ/USD | 0.02018 | 66.87 | +0.00% | 0.34x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 8 | XBT/USD | 43990.2 | 65.03 | +0.19% | 0.34x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 437.83 | 64.96 | +0.27% | 0.20x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD ⭐ | 0.25724 | 64.77 | +0.07% | 1.65x | STRONG 77/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0455013 | 63.99 | +0.10% | 0.27x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 146.2519 | 60.99 | -0.23% | 0.98x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 163.19 | 80.21 | +0.51% | 1.23x | 8106 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | TRX/USD ⭐ | 0.25724 | 62.01 | +0.07% | 1.65x | 6683 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BCH/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
