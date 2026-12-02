# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:53:01.961174+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46819943462
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c5dfeebf2db44bba1f65dad3e5d3a93492ab7a80 (atomic ledger/results publication)
**Ledger generation:** 2690 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 401 | 74.667 | 69.642 | +3.31% | +0.13% | 1.44x | 17.0 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 8.92958 | 61.668 | 54.553 | +0.27% | -0.20% | 1.81x | 4.7 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0593102 | 55.611 | 58.980 | +1.07% | -0.15% | 0.74x | 0.4 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | OP/USD | 0.0726 | 50.629 | 37.546 | +0.81% | -0.38% | 3.73x | 2.8 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ETH/USD | 1665.86 | 49.617 | 56.743 | +0.25% | -0.24% | 0.41x | 0.1 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.289676 | 46.162 | 46.133 | +0.49% | -0.10% | 1.05x | 0.3 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | QNT/USD | 144.49 | 46.130 | 37.197 | +0.76% | -0.09% | 1.94x | 7.6 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 8 | LTC/USD | 43.07 | 42.844 | 52.674 | +0.58% | -0.23% | 0.13x | 2.3 | 2026-12-02T05:52:54.926542+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 69.642 | 401 | +0.13% | 1.44x |
| 2 | XDG/USD | 58.980 | 0.0593102 | -0.15% | 0.74x |
| 3 | ETH/USD | 56.743 | 1665.86 | -0.24% | 0.41x |
| 4 | LINK/USD | 54.553 | 8.92958 | -0.20% | 1.81x |
| 5 | LTC/USD | 52.674 | 43.07 | -0.23% | 0.13x |
| 6 | TRX/USD | 46.133 | 0.289676 | -0.10% | 1.05x |
| 7 | OP/USD | 37.546 | 0.0726 | -0.38% | 3.73x |
| 8 | QNT/USD | 37.197 | 144.49 | -0.09% | 1.94x |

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

- Persisted scans: 2690; predictions: 24383; observations: 1630926.
- Matured sampled outcomes across 1/6/24/48h: 66125; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 282 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46819943462 · **Generation:** 2690 · **Legacy run:** 46819943462
**Main quote time:** 2026-12-02T05:53:01.961174+00:00 · **Legacy report time:** 2026-12-02T05:54:01.755522+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 401 | 74.67 | +0.13% | 1.44x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 8.92958 | 61.67 | -0.20% | 1.81x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0593102 | 55.61 | -0.15% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | OP/USD | 0.0726 | 50.63 | -0.38% | 3.73x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 5 | ETH/USD | 1665.86 | 49.62 | -0.24% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRX/USD | 0.289676 | 46.16 | -0.10% | 1.05x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | QNT/USD | 144.49 | 46.13 | -0.09% | 1.94x | WEAK 43/100 | HIGH 66/100 | Watch |
| 8 | LTC/USD | 43.07 | 42.84 | -0.23% | 0.13x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 400.1 | 76.02 | +0.13% | 1.44x | 11440 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
