# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:24:01.209859+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47840531084
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 77d9cb0ad42b6acf5d0179193b7856b1c58f4352 (atomic ledger/results publication)
**Ledger generation:** 3399 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.609e-06 | 87.870 | 73.564 | +2.85% | -0.14% | 3.68x | 2.8 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00053372 | 85.311 | 64.224 | +11.11% | +1.33% | 2.45x | 25.9 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XMR/USD | 314.16 | 83.269 | 90.640 | +5.34% | -0.67% | 0.60x | 3.5 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRX/USD | 0.265878 | 74.937 | 59.709 | +0.78% | +0.05% | 2.61x | 1.2 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XPL/USD | 0.0241 | 71.286 | 48.902 | +2.90% | +1.48% | 10.65x | 12.4 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.129525 | 69.490 | 56.286 | +0.49% | -0.36% | 4.26x | 4.3 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78254 | 68.452 | 66.884 | +1.73% | -0.24% | 1.27x | 0.5 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1457.63 | 62.625 | 67.250 | +1.88% | -0.07% | 0.57x | 1.9 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02657 | 61.244 | 47.374 | +1.84% | -0.23% | 6.49x | 11.3 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XLM/USD | 0.121528 | 59.147 | 59.241 | +1.56% | -0.94% | 1.46x | 3.3 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 46602 | 53.647 | 58.252 | +0.47% | -0.34% | 0.71x | 0.0 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | A/USD | 0.05601 | 52.822 | 60.885 | +7.73% | -2.15% | 1.27x | 30.4 | 2026-12-07T14:23:53.333747+00:00 | Not calibrated | WEAK 26/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.640 | 314.16 | -0.67% | 0.60x |
| 2 | PEPE/USD | 73.564 | 3.609e-06 | -0.14% | 3.68x |
| 3 | ETH/USD | 67.250 | 1457.63 | -0.07% | 0.57x |
| 4 | XRP/USD | 66.884 | 0.78254 | -0.24% | 1.27x |
| 5 | AKE/USD | 64.224 | 0.00053372 | +1.33% | 2.45x |
| 6 | A/USD | 60.885 | 0.05601 | -2.15% | 1.27x |
| 7 | TRX/USD | 59.709 | 0.265878 | +0.05% | 2.61x |
| 8 | XLM/USD | 59.241 | 0.121528 | -0.94% | 1.46x |
| 9 | XBT/USD | 58.252 | 46602 | -0.34% | 0.71x |
| 10 | ADA/USD | 56.286 | 0.129525 | -0.36% | 4.26x |
| 11 | XPL/USD | 48.902 | 0.0241 | +1.48% | 10.65x |
| 12 | KAS/USD | 47.374 | 0.02657 | -0.23% | 6.49x |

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

- Persisted scans: 3399; predictions: 31712; observations: 2061656.
- Matured sampled outcomes across 1/6/24/48h: 90265; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47840531084 · **Generation:** 3399 · **Legacy run:** 47840531084
**Main quote time:** 2026-12-07T14:24:01.209859+00:00 · **Legacy report time:** 2026-12-07T14:24:43.174833+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.609e-06 | 87.87 | -0.14% | 3.68x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | AKE/USD | 0.00053372 | 85.31 | +1.33% | 2.45x | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 3 | XMR/USD | 314.16 | 83.27 | -0.67% | 0.60x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRX/USD | 0.265878 | 74.94 | +0.05% | 2.61x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | XPL/USD ⭐ | 0.0241 | 71.29 | +1.48% | 10.65x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 6 | ADA/USD | 0.129525 | 69.49 | -0.36% | 4.26x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.78254 | 68.45 | -0.24% | 1.27x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1457.63 | 62.62 | -0.07% | 0.57x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | KAS/USD | 0.02657 | 61.24 | -0.23% | 6.49x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 10 | XLM/USD | 0.121528 | 59.15 | -0.94% | 1.46x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 46602 | 53.65 | -0.34% | 0.71x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | A/USD | 0.05601 | 52.82 | -2.15% | 1.27x | WEAK 26/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.0241 | 72.15 | +1.48% | 10.65x | 6230 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
