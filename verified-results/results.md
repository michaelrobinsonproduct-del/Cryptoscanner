# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:03:40.776213+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48217401298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9de329a0afe857f1e057ebce678264632c8b468f (atomic ledger/results publication)
**Ledger generation:** 3488 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AUD/USD | 0.65936 | 61.914 | 46.588 | +0.30% | +0.07% | 3.26x | 1.4 | 2026-12-09T03:03:37.638565+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 2 | APE/USD | 0.04199 | 61.339 | 53.553 | +4.27% | +0.53% | 1.52x | 19.1 | 2026-12-09T03:03:37.638565+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1112 | 46.781 | 46.724 | +2.87% | +0.73% | 0.64x | 9.0 | 2026-12-09T03:03:37.638565+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | W/USD | 0.007096 | 44.150 | 28.972 | +0.74% | +0.74% | 2.15x | 14.1 | 2026-12-09T03:03:37.638565+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | AZTEC/USD | 0.008704 | 31.436 | 35.892 | +1.78% | +0.59% | 0.26x | 14.9 | 2026-12-09T03:03:37.638565+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 53.553 | 0.04199 | +0.53% | 1.52x |
| 2 | PONS/USD | 46.724 | 0.1112 | +0.73% | 0.64x |
| 3 | AUD/USD | 46.588 | 0.65936 | +0.07% | 3.26x |
| 4 | AZTEC/USD | 35.892 | 0.008704 | +0.59% | 0.26x |
| 5 | W/USD | 28.972 | 0.007096 | +0.74% | 2.15x |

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

- Persisted scans: 3488; predictions: 32703; observations: 2114535.
- Matured sampled outcomes across 1/6/24/48h: 92535; gap abstentions: 35317. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48217401298 · **Generation:** 3488 · **Legacy run:** 48217401298
**Main quote time:** 2026-12-09T03:03:40.776213+00:00 · **Legacy report time:** 2026-12-09T03:04:10.498556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD ⭐ | 0.65936 | 61.91 | +0.07% | 3.26x | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | APE/USD ⭐ | 0.04199 | 61.34 | +0.53% | 1.52x | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 3 | PONS/USD | 0.1112 | 46.78 | +0.73% | 0.64x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | W/USD ⭐ | 0.007096 | 44.15 | +0.74% | 2.15x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 5 | AZTEC/USD | 0.008704 | 31.44 | +0.59% | 0.26x | WEAK 41/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04205 | 75.56 | +0.53% | 1.52x | 8906 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |
| 2 | XMR/USD | 348.01 | 60.22 | +0.46% | 1.83x | 11989 | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | AUD/USD ⭐ | 0.65947 | 56.62 | +0.07% | 3.26x | 4838 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | W/USD ⭐ | 0.007096 | 30.04 | +0.74% | 2.15x | 1664 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** AUD/USD, APE/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
