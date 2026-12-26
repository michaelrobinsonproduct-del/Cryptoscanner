# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T17:57:39.588814+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51985169187
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e27bc150fa7268a48a5c9963fadf3c3a134a021 (atomic ledger/results publication)
**Ledger generation:** 5496 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 177.9681 | 78.842 | 68.800 | +2.44% | +0.57% | 1.72x | 6.6 | 2026-12-26T17:57:35.604636+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.107971 | 67.219 | 52.599 | +3.05% | -0.08% | 5.48x | 13.3 | 2026-12-26T17:57:35.604636+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00901 | 52.035 | 47.782 | +4.77% | +0.22% | 1.31x | 33.3 | 2026-12-26T17:57:35.604636+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | CC/USD | 0.08958 | 33.871 | 40.243 | +0.98% | +0.14% | 0.29x | 7.8 | 2026-12-26T17:57:35.604636+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TON/USD | 0.737 | 22.382 | 20.526 | +0.41% | -0.27% | 1.32x | 27.2 | 2026-12-26T17:57:35.604636+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 68.800 | 177.9681 | +0.57% | 1.72x |
| 2 | CAP/USD | 52.599 | 0.107971 | -0.08% | 5.48x |
| 3 | FUN/USD | 47.782 | 0.00901 | +0.22% | 1.31x |
| 4 | CC/USD | 40.243 | 0.08958 | +0.14% | 0.29x |
| 5 | TON/USD | 20.526 | 0.737 | -0.27% | 1.32x |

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

- Persisted scans: 5496; predictions: 53193; observations: 3318896.
- Matured sampled outcomes across 1/6/24/48h: 160454; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51985169187 · **Generation:** 5496 · **Legacy run:** 51985169187
**Main quote time:** 2026-12-26T17:57:39.588814+00:00 · **Legacy report time:** 2026-12-26T17:58:08.866166+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 177.9681 | 78.84 | +0.57% | 1.72x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD | 0.107971 | 67.22 | -0.08% | 5.48x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00901 | 52.04 | +0.22% | 1.31x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 4 | CC/USD | 0.08958 | 33.87 | +0.14% | 0.29x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 5 | TON/USD | 0.737 | 22.38 | -0.27% | 1.32x | WEAK 21/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 177.9681 | 73.93 | +0.57% | 1.72x | 11543 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD ⭐ | 0.009 | 68.49 | +0.22% | 1.31x | 2150 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TAO/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
