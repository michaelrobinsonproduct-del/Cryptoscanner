# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T10:24:45.754591+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51307836112
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d3b0fc5bd46c51f75abf183b66a460739fb82cd7 (atomic ledger/results publication)
**Ledger generation:** 5140 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00833 | 55.067 | 62.929 | +4.26% | -0.84% | 0.63x | 12.0 | 2026-12-23T10:24:40.071508+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 2 | WLFI/USD | 0.00674 | 51.706 | 51.241 | +4.82% | -2.91% | 4.24x | 29.8 | 2026-12-23T10:24:40.071508+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | TRUMP/USD | 0.7639 | 37.856 | 30.646 | +0.47% | -1.26% | 2.35x | 9.2 | 2026-12-23T10:24:40.071508+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | VIRTUAL/USD | 0.2989 | 36.321 | 34.119 | +1.08% | +0.20% | 1.12x | 10.0 | 2026-12-23T10:24:40.071508+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 62.929 | 0.00833 | -0.84% | 0.63x |
| 2 | WLFI/USD | 51.241 | 0.00674 | -2.91% | 4.24x |
| 3 | VIRTUAL/USD | 34.119 | 0.2989 | +0.20% | 1.12x |
| 4 | TRUMP/USD | 30.646 | 0.7639 | -1.26% | 2.35x |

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

- Persisted scans: 5140; predictions: 49821; observations: 3104392.
- Matured sampled outcomes across 1/6/24/48h: 146427; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1039 (sampled only; not a success-rate estimate).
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

**Writer:** 51307836112 · **Generation:** 5140 · **Legacy run:** 51307836112
**Main quote time:** 2026-12-23T10:24:45.754591+00:00 · **Legacy report time:** 2026-12-23T10:25:45.855616+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00833 | 55.07 | -0.84% | 0.63x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 2 | WLFI/USD ⭐ | 0.00674 | 51.71 | -2.91% | 4.24x | MODERATE 56/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | TRUMP/USD | 0.7639 | 37.86 | -1.26% | 2.35x | MODERATE 49/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | VIRTUAL/USD | 0.2989 | 36.32 | +0.20% | 1.12x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.00674 | 73.63 | +0.60% | 7.18x | 1727 | STRONG 92/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** WLFI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
