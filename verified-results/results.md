# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T06:16:38.105983+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46588914363
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9d336469324e2498274e9bfaa38be8404facaa7f (atomic ledger/results publication)
**Ledger generation:** 2549 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.87 | 96.983 | 92.320 | +6.13% | -2.07% | 2.60x | 11.2 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | PUMP/USD | 0.002928 | 91.800 | 77.653 | +4.46% | -0.17% | 3.32x | 6.8 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1401 | 81.454 | 77.677 | +5.42% | +2.14% | 0.31x | 28.5 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ADA/USD | 0.150634 | 80.599 | 66.273 | +2.35% | -0.13% | 7.23x | 2.9 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.09058 | 78.717 | 70.289 | +8.51% | -1.31% | 3.47x | 23.2 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 3.2574 | 75.084 | 80.829 | +3.82% | -0.15% | 0.50x | 1.8 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 73.16 | 74.423 | 60.786 | +0.92% | -0.27% | 2.80x | 1.4 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.728e-06 | 70.274 | 66.476 | +3.56% | -0.16% | 1.46x | 5.4 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SKY/USD | 0.0523 | 69.317 | 66.569 | +4.96% | +0.42% | 1.06x | 9.6 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XLM/USD | 0.124898 | 67.682 | 58.181 | +0.63% | -0.14% | 2.02x | 2.5 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ICNT/USD | 0.31 | 64.481 | 65.805 | +5.69% | +0.23% | 0.75x | 16.2 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ETH/USD | 1696.06 | 63.932 | 68.680 | +1.96% | -0.02% | 0.53x | 0.1 | 2026-12-01T06:16:29.375078+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.320 | 25.87 | -2.07% | 2.60x |
| 2 | NEAR/USD | 80.829 | 3.2574 | -0.15% | 0.50x |
| 3 | XTEN/USD | 77.677 | 0.1401 | +2.14% | 0.31x |
| 4 | PUMP/USD | 77.653 | 0.002928 | -0.17% | 3.32x |
| 5 | USELESS/USD | 70.289 | 0.09058 | -1.31% | 3.47x |
| 6 | ETH/USD | 68.680 | 1696.06 | -0.02% | 0.53x |
| 7 | SKY/USD | 66.569 | 0.0523 | +0.42% | 1.06x |
| 8 | PEPE/USD | 66.476 | 3.728e-06 | -0.16% | 1.46x |
| 9 | ADA/USD | 66.273 | 0.150634 | -0.13% | 7.23x |
| 10 | ICNT/USD | 65.805 | 0.31 | +0.23% | 0.75x |
| 11 | SOL/USD | 60.786 | 73.16 | -0.27% | 2.80x |
| 12 | XLM/USD | 58.181 | 0.124898 | -0.14% | 2.02x |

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

- Persisted scans: 2549; predictions: 22784; observations: 1544835.
- Matured sampled outcomes across 1/6/24/48h: 60071; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46588914363 · **Generation:** 2549 · **Legacy run:** 46588914363
**Main quote time:** 2026-12-01T06:16:38.105983+00:00 · **Legacy report time:** 2026-12-01T06:17:23.209305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.87 | 96.98 | -2.07% | 2.60x | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | PUMP/USD | 0.002928 | 91.80 | -0.17% | 3.32x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | XTEN/USD | 0.1401 | 81.45 | +2.14% | 0.31x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 4 | ADA/USD | 0.150634 | 80.60 | -0.13% | 7.23x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | USELESS/USD | 0.09058 | 78.72 | -1.31% | 3.47x | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | NEAR/USD | 3.2574 | 75.08 | -0.15% | 0.50x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 73.16 | 74.42 | -0.27% | 2.80x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD | 3.728e-06 | 70.27 | -0.16% | 1.46x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | SKY/USD ⭐ | 0.0523 | 69.32 | +0.42% | 1.06x | STRONG 80/100 | HIGH 67/100 | Watch |
| 10 | XLM/USD | 0.124898 | 67.68 | -0.14% | 2.02x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | ICNT/USD | 0.31 | 64.48 | +0.23% | 0.75x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 12 | ETH/USD | 1696.06 | 63.93 | -0.02% | 0.53x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05226 | 79.02 | +0.42% | 1.06x | 6712 | STRONG 85/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
