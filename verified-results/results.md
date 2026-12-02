# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:13:20.098878+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46792905500
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 09b9f1e82c79db1aa3f0b5e4a3425cb2ab123ac0 (atomic ledger/results publication)
**Ledger generation:** 2668 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01498 | 74.026 | 67.493 | +5.27% | +2.16% | 0.57x | 13.4 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRX/USD | 0.289486 | 61.770 | 46.032 | +0.42% | +0.15% | 4.36x | 1.4 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | BASED/USD | 0.04486 | 59.157 | 47.205 | +3.75% | +0.65% | 1.87x | 20.1 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XMR/USD | 390.81 | 47.752 | 52.842 | +0.68% | +0.13% | 0.43x | 13.8 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 2.8949 | 31.708 | 42.023 | +1.99% | -0.54% | 0.24x | 15.2 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.07468 | 27.852 | 27.655 | +0.34% | -0.16% | 1.10x | 13.4 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | DRV/USD | 0.4191 | 20.776 | 25.474 | +0.42% | -0.40% | 0.73x | 34.7 | 2026-12-02T02:13:14.822067+00:00 | Not calibrated | WEAK 5/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 67.493 | 0.01498 | +2.16% | 0.57x |
| 2 | XMR/USD | 52.842 | 390.81 | +0.13% | 0.43x |
| 3 | BASED/USD | 47.205 | 0.04486 | +0.65% | 1.87x |
| 4 | TRX/USD | 46.032 | 0.289486 | +0.15% | 4.36x |
| 5 | PIEVERSE/USD | 42.023 | 2.8949 | -0.54% | 0.24x |
| 6 | SYRUP/USD | 27.655 | 0.07468 | -0.16% | 1.10x |
| 7 | DRV/USD | 25.474 | 0.4191 | -0.40% | 0.73x |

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

- Persisted scans: 2668; predictions: 24157; observations: 1617484.
- Matured sampled outcomes across 1/6/24/48h: 65160; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 262 (sampled only; not a success-rate estimate).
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

**Writer:** 46792905500 · **Generation:** 2668 · **Legacy run:** 46792905500
**Main quote time:** 2026-12-02T02:13:20.098878+00:00 · **Legacy report time:** 2026-12-02T02:14:20.645277+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.01498 | 74.03 | +2.16% | 0.57x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRX/USD ⭐ | 0.289486 | 61.77 | +0.15% | 4.36x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | BASED/USD ⭐ | 0.04486 | 59.16 | +0.65% | 1.87x | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 4 | XMR/USD | 390.81 | 47.75 | +0.13% | 0.43x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | PIEVERSE/USD | 2.8949 | 31.71 | -0.54% | 0.24x | WEAK 16/100 | EXTREME 87/100 | Do nothing |
| 6 | SYRUP/USD | 0.07468 | 27.85 | -0.16% | 1.10x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | DRV/USD | 0.4191 | 20.78 | -0.40% | 0.73x | WEAK 5/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.04485 | 58.62 | +0.65% | 1.87x | 949 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 2 | TRX/USD ⭐ | 0.289442 | 53.87 | +0.15% | 4.36x | 5491 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRX/USD, BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
