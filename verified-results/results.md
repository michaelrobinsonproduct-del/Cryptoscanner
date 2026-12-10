# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:09:14.175212+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48541805487
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5eef9da249b3efef0ef3da2ddab069277ed71cd (atomic ledger/results publication)
**Ledger generation:** 3674 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.091 | 75.782 | 66.158 | +4.72% | +0.44% | 1.74x | 22.0 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 25.812 | 72.561 | 77.477 | +3.85% | +0.77% | 0.12x | 8.1 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRN/USD | 0.11808 | 66.819 | 66.812 | +3.67% | -3.00% | 15.45x | 23.9 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | TAO/USD | 151.4184 | 55.161 | 58.835 | +0.86% | +0.39% | 0.44x | 4.4 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07932 | 54.740 | 50.051 | +3.15% | +0.88% | 1.03x | 18.9 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4828 | 52.263 | 48.871 | +3.07% | -0.43% | 1.55x | 10.8 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5444 | 45.026 | 51.694 | +1.10% | +0.24% | 0.21x | 1.8 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDC/USD | 0.02446 | 38.588 | 42.528 | +2.21% | +0.57% | 0.32x | 12.3 | 2026-12-10T12:09:08.675659+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.477 | 25.812 | +0.77% | 0.12x |
| 2 | STRN/USD | 66.812 | 0.11808 | -3.00% | 15.45x |
| 3 | FET/USD | 66.158 | 0.091 | +0.44% | 1.74x |
| 4 | TAO/USD | 58.835 | 151.4184 | +0.39% | 0.44x |
| 5 | DOT/USD | 51.694 | 0.5444 | +0.24% | 0.21x |
| 6 | TRUST/USD | 50.051 | 0.07932 | +0.88% | 1.03x |
| 7 | PEARL/USD | 48.871 | 1.4828 | -0.43% | 1.55x |
| 8 | XDC/USD | 42.528 | 0.02446 | +0.57% | 0.32x |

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

- Persisted scans: 3674; predictions: 34490; observations: 2225497.
- Matured sampled outcomes across 1/6/24/48h: 97293; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48541805487 · **Generation:** 3674 · **Legacy run:** 48541805487
**Main quote time:** 2026-12-10T12:09:14.175212+00:00 · **Legacy report time:** 2026-12-10T12:09:48.225577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.091 | 75.78 | +0.44% | 1.74x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD | 25.812 | 72.56 | +0.77% | 0.12x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRN/USD | 0.11808 | 66.82 | -3.00% | 15.45x | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | TAO/USD | 151.4184 | 55.16 | +0.39% | 0.44x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUST/USD ⭐ | 0.07932 | 54.74 | +0.88% | 1.03x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 6 | PEARL/USD | 1.4828 | 52.26 | -0.43% | 1.55x | WEAK 41/100 | VERY_HIGH 72/100 | Watch |
| 7 | DOT/USD | 0.5444 | 45.03 | +0.24% | 0.21x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDC/USD | 0.02446 | 38.59 | +0.57% | 0.32x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.091 | 82.77 | +0.44% | 1.74x | 6619 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUST/USD ⭐ | 0.07959 | 71.22 | +0.88% | 1.03x | 6250 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** FET/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
