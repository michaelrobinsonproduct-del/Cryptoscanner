# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T17:19:57.884416+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51391682120
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a6905ae9f3b19fdbf225929d49e8fa11d4255dd (atomic ledger/results publication)
**Ledger generation:** 5177 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2607 | 66.956 | 62.693 | +4.66% | +1.21% | 0.82x | 11.5 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1225 | 59.535 | 46.163 | +0.74% | -0.33% | 6.30x | 8.2 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 29.9 | 54.350 | 58.208 | +1.14% | -0.14% | 0.69x | 4.0 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | KAS/USD | 0.02253 | 51.367 | 36.146 | +1.08% | +0.04% | 5.79x | 13.3 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 5 | MON/USD | 0.00831 | 50.909 | 57.872 | +4.00% | -0.36% | 0.48x | 24.1 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | ONDO/USD | 0.15748 | 48.760 | 39.365 | +0.42% | +0.14% | 1.87x | 11.4 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VIRTUAL/USD | 0.3042 | 39.635 | 45.269 | +2.87% | -0.43% | 0.65x | 13.2 | 2026-12-23T17:19:52.429698+00:00 | Not calibrated | WEAK 20/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 62.693 | 0.2607 | +1.21% | 0.82x |
| 2 | VVV/USD | 58.208 | 29.9 | -0.14% | 0.69x |
| 3 | MON/USD | 57.872 | 0.00831 | -0.36% | 0.48x |
| 4 | ENA/USD | 46.163 | 0.1225 | -0.33% | 6.30x |
| 5 | VIRTUAL/USD | 45.269 | 0.3042 | -0.43% | 0.65x |
| 6 | ONDO/USD | 39.365 | 0.15748 | +0.14% | 1.87x |
| 7 | KAS/USD | 36.146 | 0.02253 | +0.04% | 5.79x |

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

- Persisted scans: 5177; predictions: 50005; observations: 3126629.
- Matured sampled outcomes across 1/6/24/48h: 147433; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1064 (sampled only; not a success-rate estimate).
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

**Writer:** 51391682120 · **Generation:** 5177 · **Legacy run:** 51391682120
**Main quote time:** 2026-12-23T17:19:57.884416+00:00 · **Legacy report time:** 2026-12-23T17:20:57.344238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2607 | 66.96 | +1.21% | 0.82x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 2 | ENA/USD | 0.1225 | 59.53 | -0.33% | 6.30x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 29.9 | 54.35 | -0.14% | 0.69x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | KAS/USD | 0.02253 | 51.37 | +0.04% | 5.79x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 5 | MON/USD | 0.00831 | 50.91 | -0.36% | 0.48x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 6 | ONDO/USD | 0.15748 | 48.76 | +0.14% | 1.87x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | VIRTUAL/USD ⭐ | 0.3042 | 39.63 | -0.43% | 0.65x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VIRTUAL/USD ⭐ | 0.3041 | 48.87 | +0.63% | 1.90x | 989 | STRONG 79/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** VIRTUAL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
