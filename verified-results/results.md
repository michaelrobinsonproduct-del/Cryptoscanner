# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:04:36.493713+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46990377567
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 10b5077b295d0db20058f0069d1c11196bff5a5c (atomic ledger/results publication)
**Ledger generation:** 2786 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.0272 | 97.261 | 82.454 | +8.76% | +2.97% | 1.00x | 22.1 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | MON/USD | 0.00912 | 93.494 | 80.123 | +5.80% | -0.33% | 5.62x | 11.0 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1218 | 75.858 | 64.102 | +5.27% | -0.65% | 19.68x | 8.2 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.2037 | 67.620 | 66.115 | +1.77% | -0.05% | 1.18x | 2.5 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AUD/USD | 0.66423 | 51.581 | 36.521 | +0.28% | +0.01% | 3.76x | 1.2 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TAO/USD | 183.0117 | 46.992 | 50.616 | +0.76% | -0.07% | 0.67x | 6.9 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XMR/USD | 391.86 | 45.844 | 55.140 | +0.95% | -0.18% | 0.16x | 13.0 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.291107 | 37.580 | 45.311 | +0.98% | -0.03% | 0.24x | 0.2 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3648.1 | 34.396 | 44.360 | +1.64% | +0.00% | 0.00x | 0.3 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | INJ/USD | 6.102 | 30.210 | 36.761 | +0.48% | -0.03% | 0.36x | 4.9 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07543 | 29.151 | 37.645 | +0.56% | -0.01% | 0.16x | 4.0 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | SPX/USD | 0.2774 | 17.326 | 26.330 | +0.33% | +0.07% | 0.06x | 14.5 | 2026-12-02T23:04:29.360424+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 82.454 | 0.0272 | +2.97% | 1.00x |
| 2 | MON/USD | 80.123 | 0.00912 | -0.33% | 5.62x |
| 3 | NEAR/USD | 66.115 | 3.2037 | -0.05% | 1.18x |
| 4 | PONS/USD | 64.102 | 0.1218 | -0.65% | 19.68x |
| 5 | XMR/USD | 55.140 | 391.86 | -0.18% | 0.16x |
| 6 | TAO/USD | 50.616 | 183.0117 | -0.07% | 0.67x |
| 7 | TRX/USD | 45.311 | 0.291107 | -0.03% | 0.24x |
| 8 | XAUT/USD | 44.360 | 3648.1 | +0.00% | 0.00x |
| 9 | CC/USD | 37.645 | 0.07543 | -0.01% | 0.16x |
| 10 | INJ/USD | 36.761 | 6.102 | -0.03% | 0.36x |
| 11 | AUD/USD | 36.521 | 0.66423 | +0.01% | 3.76x |
| 12 | SPX/USD | 26.330 | 0.2774 | +0.07% | 0.06x |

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

- Persisted scans: 2786; predictions: 25497; observations: 1689549.
- Matured sampled outcomes across 1/6/24/48h: 70708; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46990377567 · **Generation:** 2786 · **Legacy run:** 46990377567
**Main quote time:** 2026-12-02T23:04:36.493713+00:00 · **Legacy report time:** 2026-12-02T23:05:46.189148+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.0272 | 97.26 | +2.97% | 1.00x | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 2 | MON/USD | 0.00912 | 93.49 | -0.33% | 5.62x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | PONS/USD | 0.1218 | 75.86 | -0.65% | 19.68x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 4 | NEAR/USD | 3.2037 | 67.62 | -0.05% | 1.18x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | AUD/USD | 0.66423 | 51.58 | +0.01% | 3.76x | STRONG 71/100 | HIGH 60/100 | Watch |
| 6 | TAO/USD | 183.0117 | 46.99 | -0.07% | 0.67x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XMR/USD | 391.86 | 45.84 | -0.18% | 0.16x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | TRX/USD | 0.291107 | 37.58 | -0.03% | 0.24x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XAUT/USD | 3648.1 | 34.40 | +0.00% | 0.00x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 10 | INJ/USD | 6.102 | 30.21 | -0.03% | 0.36x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | CC/USD | 0.07543 | 29.15 | -0.01% | 0.16x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | SPX/USD | 0.2774 | 17.33 | +0.07% | 0.06x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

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
