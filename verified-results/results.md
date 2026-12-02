# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:33:14.776813+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46925982995
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 39cfc9aa5f3fd69db911f3f5ba276192565fcf51 (atomic ledger/results publication)
**Ledger generation:** 2751 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07721 | 65.236 | 52.108 | +2.93% | -0.37% | 3.13x | 7.8 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 2 | SENT/USD | 0.027057 | 62.650 | 69.829 | +5.51% | -1.33% | 0.95x | 0.4 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.29134 | 60.562 | 46.073 | +1.06% | -0.10% | 2.57x | 1.3 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XAUT/USD | 3634.1 | 56.236 | 41.882 | +1.25% | -0.13% | 16.84x | 0.3 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 5 | MON/USD | 0.00883 | 51.054 | 49.506 | +2.44% | +1.48% | 0.41x | 22.7 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | QNT/USD | 148.08 | 49.344 | 59.578 | +3.26% | -0.56% | 0.26x | 4.7 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PAXG/USD | 3633.21 | 42.507 | 43.881 | +1.27% | -0.15% | 0.94x | 1.5 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | TAO/USD | 182.3925 | 39.182 | 49.085 | +0.42% | -0.30% | 0.16x | 6.9 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | WIF/USD | 0.1387 | 36.367 | 36.988 | +1.39% | -0.14% | 1.01x | 7.2 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | CSPR/USD | 0.001715 | 34.189 | 38.824 | +1.20% | -0.53% | 0.80x | 0.6 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | SHIB/USD | 3.641e-06 | 32.355 | 31.013 | +0.52% | -0.25% | 1.26x | 8.2 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | VVV/USD | 24.991 | 27.466 | 37.842 | +0.27% | -0.45% | 0.19x | 6.8 | 2026-12-02T16:33:06.662384+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 69.829 | 0.027057 | -1.33% | 0.95x |
| 2 | QNT/USD | 59.578 | 148.08 | -0.56% | 0.26x |
| 3 | CC/USD | 52.108 | 0.07721 | -0.37% | 3.13x |
| 4 | MON/USD | 49.506 | 0.00883 | +1.48% | 0.41x |
| 5 | TAO/USD | 49.085 | 182.3925 | -0.30% | 0.16x |
| 6 | TRX/USD | 46.073 | 0.29134 | -0.10% | 2.57x |
| 7 | PAXG/USD | 43.881 | 3633.21 | -0.15% | 0.94x |
| 8 | XAUT/USD | 41.882 | 3634.1 | -0.13% | 16.84x |
| 9 | CSPR/USD | 38.824 | 0.001715 | -0.53% | 0.80x |
| 10 | VVV/USD | 37.842 | 24.991 | -0.45% | 0.19x |
| 11 | WIF/USD | 36.988 | 0.1387 | -0.14% | 1.01x |
| 12 | SHIB/USD | 31.013 | 3.641e-06 | -0.25% | 1.26x |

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

- Persisted scans: 2751; predictions: 25078; observations: 1668197.
- Matured sampled outcomes across 1/6/24/48h: 68947; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46925982995 · **Generation:** 2751 · **Legacy run:** 46925982995
**Main quote time:** 2026-12-02T16:33:14.776813+00:00 · **Legacy report time:** 2026-12-02T16:34:18.983464+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.07721 | 65.24 | -0.37% | 3.13x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 2 | SENT/USD | 0.027057 | 62.65 | -1.33% | 0.95x | WEAK 36/100 | VERY_HIGH 84/100 | Do nothing |
| 3 | TRX/USD | 0.29134 | 60.56 | -0.10% | 2.57x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | XAUT/USD | 3634.1 | 56.24 | -0.13% | 16.84x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 5 | MON/USD | 0.00883 | 51.05 | +1.48% | 0.41x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 6 | QNT/USD | 148.08 | 49.34 | -0.56% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PAXG/USD | 3633.21 | 42.51 | -0.15% | 0.94x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | TAO/USD | 182.3925 | 39.18 | -0.30% | 0.16x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | WIF/USD | 0.1387 | 36.37 | -0.14% | 1.01x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | CSPR/USD | 0.001715 | 34.19 | -0.53% | 0.80x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | SHIB/USD | 3.641e-06 | 32.36 | -0.25% | 1.26x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | VVV/USD | 24.991 | 27.47 | -0.45% | 0.19x | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD | 0.004844 | 82.55 | +2.30% | 3.01x | 2276 | STRONG 91/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
