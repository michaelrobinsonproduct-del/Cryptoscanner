# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T13:14:59.172797+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47341016995
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 72cf8cc2b99fc48d937a34978868626dabf98804 (atomic ledger/results publication)
**Ledger generation:** 3002 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1045 | 92.494 | 93.779 | +11.21% | -0.60% | 1.17x | 12.4 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | STRK/USD | 0.0351 | 80.702 | 68.143 | +2.69% | -0.49% | 4.59x | 11.4 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TRX/USD | 0.284052 | 54.566 | 49.654 | +0.61% | +0.30% | 1.34x | 1.2 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8238 | 40.628 | 43.872 | +0.65% | +0.27% | 0.54x | 4.9 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.563 | 38.467 | 23.178 | +0.44% | +0.06% | 4.13x | 39.7 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002613 | 36.114 | 44.128 | +0.65% | -0.27% | 0.33x | 11.5 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 2.6562 | 31.539 | 44.012 | +3.59% | -1.85% | 0.68x | 28.9 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | WEAK 11/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | MEGA/USD | 0.03784 | 29.058 | 37.042 | +2.74% | +0.27% | 0.07x | 26.4 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | DCR/USD | 9.87 | 28.297 | 35.661 | +0.69% | +0.06% | 0.23x | 1.0 | 2026-12-04T13:14:52.225597+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.779 | 0.1045 | -0.60% | 1.17x |
| 2 | STRK/USD | 68.143 | 0.0351 | -0.49% | 4.59x |
| 3 | TRX/USD | 49.654 | 0.284052 | +0.30% | 1.34x |
| 4 | PUMP/USD | 44.128 | 0.002613 | -0.27% | 0.33x |
| 5 | PIEVERSE/USD | 44.012 | 2.6562 | -1.85% | 0.68x |
| 6 | TRUMP/USD | 43.872 | 0.8238 | +0.27% | 0.54x |
| 7 | MEGA/USD | 37.042 | 0.03784 | +0.27% | 0.07x |
| 8 | DCR/USD | 35.661 | 9.87 | +0.06% | 0.23x |
| 9 | PEARL/USD | 23.178 | 1.563 | +0.06% | 4.13x |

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

- Persisted scans: 3002; predictions: 27369; observations: 1821025.
- Matured sampled outcomes across 1/6/24/48h: 75256; gap abstentions: 29934. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47341016995 · **Generation:** 3002 · **Legacy run:** 47341016995
**Main quote time:** 2026-12-04T13:14:59.172797+00:00 · **Legacy report time:** 2026-12-04T13:15:26.346107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1045 | 92.49 | -0.60% | 1.17x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 2 | STRK/USD | 0.0351 | 80.70 | -0.49% | 4.59x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 3 | TRX/USD ⭐ | 0.284052 | 54.57 | +0.30% | 1.34x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD | 0.8238 | 40.63 | +0.27% | 0.54x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD | 1.563 | 38.47 | +0.06% | 4.13x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 6 | PUMP/USD | 0.002613 | 36.11 | -0.27% | 0.33x | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | PIEVERSE/USD | 2.6562 | 31.54 | -1.85% | 0.68x | WEAK 11/100 | EXTREME 97/100 | Do nothing |
| 8 | MEGA/USD | 0.03784 | 29.06 | +0.27% | 0.07x | WEAK 35/100 | EXTREME 94/100 | Do nothing |
| 9 | DCR/USD | 9.87 | 28.30 | +0.06% | 0.23x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.283983 | 54.69 | +0.30% | 1.71x | 5571 | STRONG 82/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
