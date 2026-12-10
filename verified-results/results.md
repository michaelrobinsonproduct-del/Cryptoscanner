# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T09:29:45.236128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48514225459
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2dce8d8d831d8ab24345e668c26b156693e0b189 (atomic ledger/results publication)
**Ledger generation:** 3658 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.52 | 64.467 | 52.994 | +0.26% | +0.32% | 1.99x | 7.7 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5447 | 54.156 | 55.659 | +1.15% | -0.24% | 0.97x | 1.8 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | XDC/USD | 0.02482 | 51.850 | 48.920 | +3.72% | +1.51% | 0.54x | 20.2 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0882 | 44.796 | 43.441 | +1.50% | +0.23% | 1.02x | 22.7 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | STRN/USD | 0.115358 | 42.009 | 49.117 | +1.28% | -1.49% | 1.03x | 22.4 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.7715 | 32.284 | 34.394 | +0.65% | +0.56% | 0.51x | 9.1 | 2026-12-10T09:29:38.446040+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DOT/USD | 55.659 | 0.5447 | -0.24% | 0.97x |
| 2 | TAO/USD | 52.994 | 150.52 | +0.32% | 1.99x |
| 3 | STRN/USD | 49.117 | 0.115358 | -1.49% | 1.03x |
| 4 | XDC/USD | 48.920 | 0.02482 | +1.51% | 0.54x |
| 5 | FET/USD | 43.441 | 0.0882 | +0.23% | 1.02x |
| 6 | TRUMP/USD | 34.394 | 0.7715 | +0.56% | 0.51x |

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

- Persisted scans: 3658; predictions: 34392; observations: 2216055.
- Matured sampled outcomes across 1/6/24/48h: 96879; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48514225459 · **Generation:** 3658 · **Legacy run:** 48514225459
**Main quote time:** 2026-12-10T09:29:45.236128+00:00 · **Legacy report time:** 2026-12-10T09:30:29.134396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 150.52 | 64.47 | +0.32% | 1.99x | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | DOT/USD | 0.5447 | 54.16 | -0.24% | 0.97x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 3 | XDC/USD | 0.02482 | 51.85 | +1.51% | 0.54x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 4 | FET/USD ⭐ | 0.0882 | 44.80 | +0.23% | 1.02x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 5 | STRN/USD | 0.115358 | 42.01 | -1.49% | 1.03x | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing |
| 6 | TRUMP/USD | 0.7715 | 32.28 | +0.56% | 0.51x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.13 | 51.58 | +0.18% | 1.78x | 10910 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 2 | FET/USD ⭐ | 0.0882 | 49.03 | +0.11% | 1.04x | 7227 | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
