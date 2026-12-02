# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T21:51:51.774063+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46977603928
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8366688cac3cb58fabd67cb6afbf9e43e9c48851 (atomic ledger/results publication)
**Ledger generation:** 2781 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1227 | 79.869 | 69.428 | +6.05% | +0.00% | 2.04x | 8.2 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2721 | 73.229 | 79.516 | +3.94% | -0.27% | 0.51x | 6.1 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TAO/USD | 184.1561 | 73.061 | 56.970 | +1.39% | +0.22% | 4.20x | 5.4 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | USELESS/USD | 0.10039 | 71.539 | 76.215 | +8.56% | -0.01% | 0.54x | 13.0 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XMR/USD | 392.35 | 68.728 | 61.956 | +1.08% | +0.60% | 1.38x | 0.8 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | MON/USD | 0.00905 | 65.073 | 68.288 | +4.99% | -0.22% | 0.79x | 22.1 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | SPACE/USD | 0.00645 | 61.803 | 66.677 | +5.43% | +0.72% | 0.15x | 6.2 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | RIVER/USD | 0.8394 | 55.426 | 59.008 | +6.25% | -0.64% | 0.96x | 34.6 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 23/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.026532 | 47.175 | 52.246 | +3.46% | +0.16% | 0.41x | 7.2 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XAUT/USD | 3649.1 | 45.435 | 44.451 | +1.67% | -0.04% | 1.12x | 0.3 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PAXG/USD | 3646.3 | 42.237 | 47.786 | +1.63% | -0.02% | 0.46x | 0.4 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.290909 | 40.597 | 44.859 | +0.91% | -0.05% | 0.60x | 0.2 | 2026-12-02T21:51:41.346985+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 79.516 | 3.2721 | -0.27% | 0.51x |
| 2 | USELESS/USD | 76.215 | 0.10039 | -0.01% | 0.54x |
| 3 | PONS/USD | 69.428 | 0.1227 | +0.00% | 2.04x |
| 4 | MON/USD | 68.288 | 0.00905 | -0.22% | 0.79x |
| 5 | SPACE/USD | 66.677 | 0.00645 | +0.72% | 0.15x |
| 6 | XMR/USD | 61.956 | 392.35 | +0.60% | 1.38x |
| 7 | RIVER/USD | 59.008 | 0.8394 | -0.64% | 0.96x |
| 8 | TAO/USD | 56.970 | 184.1561 | +0.22% | 4.20x |
| 9 | SENT/USD | 52.246 | 0.026532 | +0.16% | 0.41x |
| 10 | PAXG/USD | 47.786 | 3646.3 | -0.02% | 0.46x |
| 11 | TRX/USD | 44.859 | 0.290909 | -0.05% | 0.60x |
| 12 | XAUT/USD | 44.451 | 3649.1 | -0.04% | 1.12x |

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

- Persisted scans: 2781; predictions: 25438; observations: 1686499.
- Matured sampled outcomes across 1/6/24/48h: 70374; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 350 (sampled only; not a success-rate estimate).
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

**Writer:** 46977603928 · **Generation:** 2781 · **Legacy run:** 46977603928
**Main quote time:** 2026-12-02T21:51:51.774063+00:00 · **Legacy report time:** 2026-12-02T21:53:08.043800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1227 | 79.87 | +0.00% | 2.04x | STRONG 85/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 3.2721 | 73.23 | -0.27% | 0.51x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | TAO/USD | 184.1561 | 73.06 | +0.22% | 4.20x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD | 0.10039 | 71.54 | -0.01% | 0.54x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | XMR/USD | 392.35 | 68.73 | +0.60% | 1.38x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | MON/USD | 0.00905 | 65.07 | -0.22% | 0.79x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | SPACE/USD | 0.00645 | 61.80 | +0.72% | 0.15x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 8 | RIVER/USD | 0.8394 | 55.43 | -0.64% | 0.96x | WEAK 23/100 | EXTREME 85/100 | Do nothing |
| 9 | SENT/USD | 0.026532 | 47.18 | +0.16% | 0.41x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 10 | XAUT/USD | 3649.1 | 45.44 | -0.04% | 1.12x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | PAXG/USD | 3646.3 | 42.24 | -0.02% | 0.46x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TRX/USD | 0.290909 | 40.60 | -0.05% | 0.60x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
