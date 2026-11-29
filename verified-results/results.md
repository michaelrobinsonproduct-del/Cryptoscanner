# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T06:18:13.557868+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46232591829
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ba662b58682241aed25b458c84f5e81d6520b362 (atomic ledger/results publication)
**Ledger generation:** 2263 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05585 | 105.770 | 92.029 | +6.06% | -0.25% | 2.65x | 10.8 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SOL/USD | 70.8 | 71.907 | 57.472 | +0.45% | -0.11% | 6.14x | 1.4 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 9.23793 | 70.723 | 57.296 | +2.19% | -0.31% | 9.56x | 2.7 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.31 | 56.218 | 60.005 | +0.94% | -0.08% | 0.66x | 3.2 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 727.46 | 54.326 | 61.566 | +1.14% | -0.34% | 0.45x | 2.9 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | WLD/USD | 0.2418 | 51.416 | 35.795 | +0.75% | +0.12% | 6.14x | 4.1 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 7 | TRX/USD | 0.300605 | 33.016 | 38.714 | +0.38% | +0.10% | 0.38x | 0.0 | 2026-11-29T06:18:06.675035+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.029 | 0.05585 | -0.25% | 2.65x |
| 2 | ZEC/USD | 61.566 | 727.46 | -0.34% | 0.45x |
| 3 | HYPE/USD | 60.005 | 63.31 | -0.08% | 0.66x |
| 4 | SOL/USD | 57.472 | 70.8 | -0.11% | 6.14x |
| 5 | LINK/USD | 57.296 | 9.23793 | -0.31% | 9.56x |
| 6 | TRX/USD | 38.714 | 0.300605 | +0.10% | 0.38x |
| 7 | WLD/USD | 35.795 | 0.2418 | +0.12% | 6.14x |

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

- Persisted scans: 2263; predictions: 19864; observations: 1370581.
- Matured sampled outcomes across 1/6/24/48h: 49618; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46232591829 · **Generation:** 2263 · **Legacy run:** 46232591829
**Main quote time:** 2026-11-29T06:18:13.557868+00:00 · **Legacy report time:** 2026-11-29T06:18:55.851998+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05585 | 105.77 | -0.25% | 2.65x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | SOL/USD | 70.8 | 71.91 | -0.11% | 6.14x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 9.23793 | 70.72 | -0.31% | 9.56x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 63.31 | 56.22 | -0.08% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ZEC/USD | 727.46 | 54.33 | -0.34% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | WLD/USD | 0.2418 | 51.42 | +0.12% | 6.14x | STRONG 71/100 | HIGH 60/100 | Watch |
| 7 | TRX/USD | 0.300605 | 33.02 | +0.10% | 0.38x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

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
