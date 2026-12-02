# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T22:16:29.046778+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46982040240
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 30d8f3c47d7810a11c337c496b6ce65af3f4db2d (atomic ledger/results publication)
**Ledger generation:** 2783 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 397.11 | 80.701 | 66.337 | +2.30% | +0.47% | 2.20x | 9.6 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2489 | 76.632 | 75.721 | +3.20% | -0.27% | 1.23x | 3.4 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | MON/USD | 0.00915 | 75.381 | 76.722 | +6.15% | +0.33% | 0.70x | 21.9 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1227 | 68.955 | 69.437 | +6.05% | -0.16% | 1.03x | 8.2 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | SPACE/USD | 0.006462 | 68.717 | 56.449 | +5.62% | +0.20% | 2.13x | 29.4 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TAO/USD | 184.8636 | 61.740 | 58.550 | +1.78% | +0.13% | 1.25x | 8.0 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XAUT/USD | 3647.6 | 58.673 | 43.741 | +1.62% | -0.01% | 5.75x | 1.4 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6694 | 50.716 | 50.992 | +0.31% | +0.15% | 0.90x | 3.0 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 8.9399 | 49.633 | 49.198 | +0.39% | +0.17% | 0.96x | 1.7 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SENT/USD | 0.026446 | 46.964 | 49.496 | +3.12% | -0.35% | 0.92x | 7.9 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.291153 | 46.962 | 45.124 | +1.00% | +0.05% | 1.16x | 0.8 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PAXG/USD | 3646.27 | 44.569 | 47.263 | +1.63% | -0.07% | 0.77x | 1.3 | 2026-12-02T22:16:17.852229+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.722 | 0.00915 | +0.33% | 0.70x |
| 2 | NEAR/USD | 75.721 | 3.2489 | -0.27% | 1.23x |
| 3 | PONS/USD | 69.437 | 0.1227 | -0.16% | 1.03x |
| 4 | XMR/USD | 66.337 | 397.11 | +0.47% | 2.20x |
| 5 | TAO/USD | 58.550 | 184.8636 | +0.13% | 1.25x |
| 6 | SPACE/USD | 56.449 | 0.006462 | +0.20% | 2.13x |
| 7 | SUI/USD | 50.992 | 0.6694 | +0.15% | 0.90x |
| 8 | SENT/USD | 49.496 | 0.026446 | -0.35% | 0.92x |
| 9 | LINK/USD | 49.198 | 8.9399 | +0.17% | 0.96x |
| 10 | PAXG/USD | 47.263 | 3646.27 | -0.07% | 0.77x |
| 11 | TRX/USD | 45.124 | 0.291153 | +0.05% | 1.16x |
| 12 | XAUT/USD | 43.741 | 3647.6 | -0.01% | 5.75x |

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

- Persisted scans: 2783; predictions: 25462; observations: 1687719.
- Matured sampled outcomes across 1/6/24/48h: 70483; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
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

**Writer:** 46982040240 · **Generation:** 2783 · **Legacy run:** 46982040240
**Main quote time:** 2026-12-02T22:16:29.046778+00:00 · **Legacy report time:** 2026-12-02T22:17:48.279667+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 397.11 | 80.70 | +0.47% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.2489 | 76.63 | -0.27% | 1.23x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | MON/USD | 0.00915 | 75.38 | +0.33% | 0.70x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 4 | PONS/USD | 0.1227 | 68.95 | -0.16% | 1.03x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |
| 5 | SPACE/USD ⭐ | 0.006462 | 68.72 | +0.20% | 2.13x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 6 | TAO/USD ⭐ | 184.8636 | 61.74 | +0.13% | 1.25x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | XAUT/USD | 3647.6 | 58.67 | -0.01% | 5.75x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | SUI/USD | 0.6694 | 50.72 | +0.15% | 0.90x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 8.9399 | 49.63 | +0.17% | 0.96x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 10 | SENT/USD | 0.026446 | 46.96 | -0.35% | 0.92x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | TRX/USD | 0.291153 | 46.96 | +0.05% | 1.16x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 12 | PAXG/USD | 3646.27 | 44.57 | -0.07% | 0.77x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006462 | 78.84 | +0.20% | 2.13x | 6094 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 397.67 | 75.00 | +0.47% | 2.20x | 11709 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 184.8636 | 56.81 | +0.13% | 1.25x | 5264 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, SPACE/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
