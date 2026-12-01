# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T01:52:54.421435+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46556378933
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d4bf7225003d056085e48619348d2b3525c6ab8c (atomic ledger/results publication)
**Ledger generation:** 2522 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1409 | 71.793 | 83.085 | +6.02% | -0.91% | 0.33x | 21.3 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | ICNT/USD | 0.3283 | 70.214 | 58.738 | +11.93% | +0.58% | 1.86x | 39.7 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07189 | 60.772 | 43.883 | +2.64% | +0.38% | 13.84x | 12.5 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ADA/USD | 0.147709 | 53.761 | 48.467 | +0.36% | +0.49% | 1.29x | 2.9 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.05206 | 53.022 | 50.324 | +0.39% | +0.54% | 1.00x | 1.9 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XTZ/USD | 0.22869 | 42.168 | 28.041 | +0.56% | -0.17% | 3.93x | 14.0 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.08024 | 33.681 | 40.208 | +1.30% | +0.31% | 0.19x | 5.0 | 2026-12-01T01:52:47.661498+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 83.085 | 0.1409 | -0.91% | 0.33x |
| 2 | ICNT/USD | 58.738 | 0.3283 | +0.58% | 1.86x |
| 3 | NIGHT/USD | 50.324 | 0.05206 | +0.54% | 1.00x |
| 4 | ADA/USD | 48.467 | 0.147709 | +0.49% | 1.29x |
| 5 | SYRUP/USD | 43.883 | 0.07189 | +0.38% | 13.84x |
| 6 | ALGO/USD | 40.208 | 0.08024 | +0.31% | 0.19x |
| 7 | XTZ/USD | 28.041 | 0.22869 | -0.17% | 3.93x |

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

- Persisted scans: 2522; predictions: 22465; observations: 1528367.
- Matured sampled outcomes across 1/6/24/48h: 59042; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46556378933 · **Generation:** 2522 · **Legacy run:** 46556378933
**Main quote time:** 2026-12-01T01:52:54.421435+00:00 · **Legacy report time:** 2026-12-01T01:54:06.407484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1409 | 71.79 | -0.91% | 0.33x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 2 | ICNT/USD ⭐ | 0.3283 | 70.21 | +0.58% | 1.86x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | SYRUP/USD ⭐ | 0.07189 | 60.77 | +0.38% | 13.84x | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 4 | ADA/USD ⭐ | 0.147709 | 53.76 | +0.49% | 1.29x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.05206 | 53.02 | +0.54% | 1.00x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | XTZ/USD | 0.22869 | 42.17 | -0.17% | 3.93x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 7 | ALGO/USD | 0.08024 | 33.68 | +0.31% | 0.19x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3307 | 72.63 | +0.58% | 1.86x | 2076 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.07196 | 64.62 | +0.38% | 13.84x | 2592 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 3 | ADA/USD ⭐ | 0.147792 | 46.80 | +0.49% | 1.29x | 7262 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ICNT/USD, SYRUP/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
