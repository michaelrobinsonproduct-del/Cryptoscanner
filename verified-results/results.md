# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T00:58:08.830294+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50939552940
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e5b0baeb25eacab49791cc0d70e8465a475d44d (atomic ledger/results publication)
**Ledger generation:** 4948 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.0338 | 95.954 | 65.575 | +10.53% | +6.32% | 1.54x | 29.6 | 2026-12-22T00:58:04.201280+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15507 | 94.071 | 82.621 | +5.00% | +2.07% | 1.11x | 14.8 | 2026-12-22T00:58:04.201280+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 3 | QNT/USD | 116.1 | 23.748 | 31.587 | +0.37% | -0.01% | 0.22x | 12.9 | 2026-12-22T00:58:04.201280+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0792 | 22.184 | 23.553 | +0.25% | +0.13% | 0.80x | 25.3 | 2026-12-22T00:58:04.201280+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 82.621 | 0.15507 | +2.07% | 1.11x |
| 2 | GEN/USD | 65.575 | 0.0338 | +6.32% | 1.54x |
| 3 | QNT/USD | 31.587 | 116.1 | -0.01% | 0.22x |
| 4 | FET/USD | 23.553 | 0.0792 | +0.13% | 0.80x |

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

- Persisted scans: 4948; predictions: 48158; observations: 2989708.
- Matured sampled outcomes across 1/6/24/48h: 141670; gap abstentions: 48511. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50939552940 · **Generation:** 4948 · **Legacy run:** 50939552940
**Main quote time:** 2026-12-22T00:58:08.830294+00:00 · **Legacy report time:** 2026-12-22T00:58:57.174726+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.0338 | 95.95 | +6.32% | 1.54x | STRONG 93/100 | VERY_HIGH 82/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15507 | 94.07 | +2.07% | 1.11x | STRONG 87/100 | HIGH 68/100 | Watch |
| 3 | QNT/USD | 116.1 | 23.75 | -0.01% | 0.22x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 4 | FET/USD | 0.0792 | 22.18 | +0.13% | 0.80x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15544 | 91.65 | +2.07% | 1.11x | 25216 | STRONG 86/100 | HIGH 68/100 | Watch |
| 2 | GEN/USD ⭐ | 0.03391 | 83.39 | +6.32% | 1.54x | 5112 | STRONG 82/100 | EXTREME 92/100 | Do nothing |

**Same-run overlap:** GEN/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
