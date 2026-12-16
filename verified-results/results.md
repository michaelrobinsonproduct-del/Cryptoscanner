# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T08:59:22.308104+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49758043152
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b5900479dd020a4518bde04a67fb0df9e285ffaa (atomic ledger/results publication)
**Ledger generation:** 4361 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.024 | 79.044 | 74.466 | +4.37% | +0.49% | 1.21x | 10.8 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TAO/USD | 151.3028 | 77.466 | 84.766 | +4.77% | +0.25% | 0.14x | 7.3 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8172 | 76.621 | 75.158 | +7.81% | +0.26% | 1.02x | 7.3 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.07565 | 73.845 | 62.685 | +3.80% | +0.93% | 1.65x | 5.3 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 41.84 | 71.280 | 72.616 | +3.03% | -0.52% | 1.13x | 7.2 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.53e-06 | 70.709 | 56.976 | +2.11% | -0.25% | 4.46x | 2.8 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.8 | 66.357 | 74.191 | +2.85% | -0.17% | 0.30x | 1.6 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LINK/USD | 6.96675 | 63.014 | 49.312 | +0.63% | -0.26% | 3.60x | 4.8 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 55.46 | 62.377 | 61.369 | +1.17% | -0.18% | 1.19x | 3.6 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5439 | 61.166 | 47.998 | +1.93% | -0.37% | 5.38x | 1.8 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XMR/USD | 356.53 | 60.399 | 63.992 | +2.07% | -0.11% | 0.69x | 11.0 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.120327 | 58.575 | 46.385 | +0.73% | -0.56% | 19.95x | 3.1 | 2026-12-16T08:59:13.456561+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 84.766 | 151.3028 | +0.25% | 0.14x |
| 2 | TRUMP/USD | 75.158 | 0.8172 | +0.26% | 1.02x |
| 3 | VVV/USD | 74.466 | 24.024 | +0.49% | 1.21x |
| 4 | HYPE/USD | 74.191 | 63.8 | -0.17% | 0.30x |
| 5 | LTC/USD | 72.616 | 41.84 | -0.52% | 1.13x |
| 6 | XMR/USD | 63.992 | 356.53 | -0.11% | 0.69x |
| 7 | CC/USD | 62.685 | 0.07565 | +0.93% | 1.65x |
| 8 | SOL/USD | 61.369 | 55.46 | -0.18% | 1.19x |
| 9 | PEPE/USD | 56.976 | 3.53e-06 | -0.25% | 4.46x |
| 10 | LINK/USD | 49.312 | 6.96675 | -0.26% | 3.60x |
| 11 | DOT/USD | 47.998 | 0.5439 | -0.37% | 5.38x |
| 12 | ADA/USD | 46.385 | 0.120327 | -0.56% | 19.95x |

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

- Persisted scans: 4361; predictions: 42226; observations: 2636633.
- Matured sampled outcomes across 1/6/24/48h: 124145; gap abstentions: 39565. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49758043152 · **Generation:** 4361 · **Legacy run:** 49758043152
**Main quote time:** 2026-12-16T08:59:22.308104+00:00 · **Legacy report time:** 2026-12-16T08:59:53.823114+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.024 | 79.04 | +0.49% | 1.21x | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | TAO/USD | 151.3028 | 77.47 | +0.25% | 0.14x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8172 | 76.62 | +0.26% | 1.02x | STRONG 83/100 | HIGH 67/100 | Watch |
| 4 | CC/USD ⭐ | 0.07565 | 73.85 | +0.93% | 1.65x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 41.84 | 71.28 | -0.52% | 1.13x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | PEPE/USD | 3.53e-06 | 70.71 | -0.25% | 4.46x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 63.8 | 66.36 | -0.17% | 0.30x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | LINK/USD | 6.96675 | 63.01 | -0.26% | 3.60x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 55.46 | 62.38 | -0.18% | 1.19x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | DOT/USD | 0.5439 | 61.17 | -0.37% | 5.38x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 11 | XMR/USD | 356.53 | 60.40 | -0.11% | 0.69x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | ADA/USD | 0.120327 | 58.57 | -0.56% | 19.95x | MODERATE 59/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.004 | 89.72 | +0.49% | 1.21x | 10107 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8176 | 80.80 | +0.26% | 1.02x | 5045 | STRONG 85/100 | HIGH 67/100 | Watch |
| 3 | CC/USD ⭐ | 0.0756 | 79.17 | +0.93% | 1.65x | 6744 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, TRUMP/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
