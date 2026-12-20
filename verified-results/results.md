# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T01:56:59.551304+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50566975718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 733c089ab7fbebad98439727bf9334beffe3343b (atomic ledger/results publication)
**Ledger generation:** 4737 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.678 | 66.368 | 70.339 | +3.86% | -0.18% | 0.69x | 6.4 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1607 | 60.838 | 56.669 | +4.49% | -0.06% | 1.45x | 12.4 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.253 | 57.574 | 55.157 | +4.63% | +0.33% | 1.08x | 21.6 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | HYPE/USD | 66.75 | 46.525 | 56.988 | +0.39% | -0.13% | 0.02x | 1.5 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | GEN/USD | 0.02412 | 35.736 | 20.113 | +0.71% | +0.12% | 3.19x | 33.2 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | DCR/USD | 7.671 | 31.662 | 30.335 | +0.80% | +0.46% | 0.90x | 13.0 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | GALA/USD | 0.001005 | 23.415 | 27.267 | +2.34% | +0.80% | 0.22x | 39.9 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | USELESS/USD | 0.11382 | 17.705 | 26.864 | +0.41% | -0.56% | 0.36x | 22.0 | 2026-12-20T01:56:53.276257+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.339 | 29.678 | -0.18% | 0.69x |
| 2 | HYPE/USD | 56.988 | 66.75 | -0.13% | 0.02x |
| 3 | PONS/USD | 56.669 | 0.1607 | -0.06% | 1.45x |
| 4 | RIVER/USD | 55.157 | 1.253 | +0.33% | 1.08x |
| 5 | DCR/USD | 30.335 | 7.671 | +0.46% | 0.90x |
| 6 | GALA/USD | 27.267 | 0.001005 | +0.80% | 0.22x |
| 7 | USELESS/USD | 26.864 | 0.11382 | -0.56% | 0.36x |
| 8 | GEN/USD | 20.113 | 0.02412 | +0.12% | 3.19x |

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

- Persisted scans: 4737; predictions: 46673; observations: 2862385.
- Matured sampled outcomes across 1/6/24/48h: 137614; gap abstentions: 45194. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50566975718 · **Generation:** 4737 · **Legacy run:** 50566975718
**Main quote time:** 2026-12-20T01:56:59.551304+00:00 · **Legacy report time:** 2026-12-20T01:57:29.450326+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.678 | 66.37 | -0.18% | 0.69x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 2 | PONS/USD | 0.1607 | 60.84 | -0.06% | 1.45x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.253 | 57.57 | +0.33% | 1.08x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 4 | HYPE/USD | 66.75 | 46.53 | -0.13% | 0.02x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | GEN/USD | 0.02412 | 35.74 | +0.12% | 3.19x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | DCR/USD | 7.671 | 31.66 | +0.46% | 0.90x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 7 | GALA/USD | 0.001005 | 23.41 | +0.80% | 0.22x | WEAK 27/100 | EXTREME 94/100 | Do nothing |
| 8 | USELESS/USD | 0.11382 | 17.70 | -0.56% | 0.36x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2542 | 73.45 | +0.33% | 1.08x | 4204 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
