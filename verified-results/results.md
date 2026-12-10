# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T10:08:57.871792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48521171736
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 418cd86724374a840fe52741dad6a9eeb46dfeaf (atomic ledger/results publication)
**Ledger generation:** 3662 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 600; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.373 | 75.869 | 59.790 | +2.08% | +0.40% | 2.41x | 15.8 | 2026-12-10T10:08:53.483085+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XDC/USD | 0.02468 | 53.728 | 46.889 | +3.13% | +0.08% | 1.64x | 16.2 | 2026-12-10T10:08:53.483085+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5403 | 43.586 | 48.893 | +0.33% | -0.59% | 0.76x | 3.7 | 2026-12-10T10:08:53.483085+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0879 | 32.181 | 40.582 | +1.15% | -0.45% | 0.39x | 22.7 | 2026-12-10T10:08:53.483085+00:00 | Not calibrated | WEAK 11/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 59.790 | 25.373 | +0.40% | 2.41x |
| 2 | DOT/USD | 48.893 | 0.5403 | -0.59% | 0.76x |
| 3 | XDC/USD | 46.889 | 0.02468 | +0.08% | 1.64x |
| 4 | FET/USD | 40.582 | 0.0879 | -0.45% | 0.39x |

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

- Persisted scans: 3662; predictions: 34415; observations: 2218452.
- Matured sampled outcomes across 1/6/24/48h: 96970; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48521171736 · **Generation:** 3662 · **Legacy run:** 48521171736
**Main quote time:** 2026-12-10T10:08:57.871792+00:00 · **Legacy report time:** 2026-12-10T10:09:31.939683+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.373 | 75.87 | +0.40% | 2.41x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | XDC/USD ⭐ | 0.02468 | 53.73 | +0.08% | 1.64x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 3 | DOT/USD | 0.5403 | 43.59 | -0.59% | 0.76x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 4 | FET/USD | 0.0879 | 32.18 | -0.45% | 0.39x | WEAK 11/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.481 | 72.97 | +0.40% | 2.41x | 11144 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | XDC/USD ⭐ | 0.02468 | 64.27 | +0.08% | 1.64x | 4078 | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
