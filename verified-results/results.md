# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T18:48:51.746516+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46943532423
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e09314440f78551afadba3127da0d7d4a9207cd6 (atomic ledger/results publication)
**Ledger generation:** 2765 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.0022 | 85.266 | 68.180 | +5.77% | +1.21% | 2.11x | 26.4 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SPACE/USD | 0.0065 | 75.718 | 71.642 | +6.24% | -2.09% | 2.45x | 7.7 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 3 | SENT/USD | 0.026542 | 66.792 | 55.786 | +3.50% | -0.80% | 2.68x | 0.4 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | LINK/USD | 8.93573 | 64.365 | 48.611 | +0.34% | +0.15% | 8.67x | 2.9 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00888 | 62.486 | 59.761 | +3.02% | +0.45% | 1.05x | 11.3 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.09971 | 62.344 | 68.468 | +7.83% | -0.24% | 0.51x | 27.2 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3640.8 | 58.454 | 42.877 | +1.43% | +0.12% | 9.45x | 0.3 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 8 | CC/USD | 0.07671 | 57.227 | 47.493 | +2.27% | -0.05% | 2.00x | 7.8 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 9 | QNT/USD | 144.16 | 54.271 | 43.028 | +0.53% | -0.75% | 34.54x | 4.9 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1205 | 53.200 | 55.823 | +4.15% | +0.58% | 0.45x | 8.3 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | TAO/USD | 182.7411 | 46.477 | 51.106 | +0.61% | +0.04% | 0.52x | 6.0 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.291242 | 39.365 | 47.222 | +1.03% | +0.07% | 0.18x | 0.0 | 2026-12-02T18:48:44.780787+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 71.642 | 0.0065 | -2.09% | 2.45x |
| 2 | USELESS/USD | 68.468 | 0.09971 | -0.24% | 0.51x |
| 3 | PIEVERSE/USD | 68.180 | 3.0022 | +1.21% | 2.11x |
| 4 | MON/USD | 59.761 | 0.00888 | +0.45% | 1.05x |
| 5 | PONS/USD | 55.823 | 0.1205 | +0.58% | 0.45x |
| 6 | SENT/USD | 55.786 | 0.026542 | -0.80% | 2.68x |
| 7 | TAO/USD | 51.106 | 182.7411 | +0.04% | 0.52x |
| 8 | LINK/USD | 48.611 | 8.93573 | +0.15% | 8.67x |
| 9 | CC/USD | 47.493 | 0.07671 | -0.05% | 2.00x |
| 10 | TRX/USD | 47.222 | 0.291242 | +0.07% | 0.18x |
| 11 | QNT/USD | 43.028 | 144.16 | -0.75% | 34.54x |
| 12 | XAUT/USD | 42.877 | 3640.8 | +0.12% | 9.45x |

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

- Persisted scans: 2765; predictions: 25246; observations: 1676739.
- Matured sampled outcomes across 1/6/24/48h: 69566; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 332 (sampled only; not a success-rate estimate).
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

**Writer:** 46943532423 · **Generation:** 2765 · **Legacy run:** 46943532423
**Main quote time:** 2026-12-02T18:48:51.746516+00:00 · **Legacy report time:** 2026-12-02T18:49:51.147179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.0022 | 85.27 | +1.21% | 2.11x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | SPACE/USD | 0.0065 | 75.72 | -2.09% | 2.45x | MODERATE 68/100 | VERY_HIGH 70/100 | Do nothing |
| 3 | SENT/USD | 0.026542 | 66.79 | -0.80% | 2.68x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 4 | LINK/USD ⭐ | 8.93573 | 64.36 | +0.15% | 8.67x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | MON/USD ⭐ | 0.00888 | 62.49 | +0.45% | 1.05x | STRONG 71/100 | HIGH 68/100 | Watch |
| 6 | USELESS/USD | 0.09971 | 62.34 | -0.24% | 0.51x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 7 | XAUT/USD ⭐ | 3640.8 | 58.45 | +0.12% | 9.45x | STRONG 84/100 | HIGH 60/100 | Watch |
| 8 | CC/USD | 0.07671 | 57.23 | -0.05% | 2.00x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 9 | QNT/USD | 144.16 | 54.27 | -0.75% | 34.54x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | PONS/USD | 0.1205 | 53.20 | +0.58% | 0.45x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 11 | TAO/USD | 182.7411 | 46.48 | +0.04% | 0.52x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.291242 | 39.37 | +0.07% | 0.18x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.0012 | 84.62 | +1.21% | 2.11x | 4917 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00892 | 73.91 | +0.45% | 1.05x | 14439 | STRONG 77/100 | HIGH 68/100 | Watch |
| 3 | LINK/USD ⭐ | 8.92801 | 55.31 | +0.15% | 8.67x | 5315 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XAUT/USD ⭐ | 3640.8 | 54.24 | +0.12% | 9.45x | 1493 | STRONG 82/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, LINK/USD, MON/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
