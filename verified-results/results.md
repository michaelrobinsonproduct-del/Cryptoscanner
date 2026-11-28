# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T23:03:16.985526+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46199365701
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d00c5d813693c73c025fb7a9c5f3ae1ee1c41257 (atomic ledger/results publication)
**Ledger generation:** 2218 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 431.66 | 98.756 | 90.659 | +5.99% | +0.75% | 1.44x | 12.5 | 2026-11-28T23:03:12.779697+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05249 | 82.571 | 79.543 | +4.48% | +0.27% | 1.17x | 7.6 | 2026-11-28T23:03:12.779697+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SENT/USD | 0.02516 | 71.185 | 69.703 | +6.10% | +1.25% | 0.52x | 8.8 | 2026-11-28T23:03:12.779697+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | BCH/USD | 211.39 | 64.325 | 48.993 | +2.12% | +0.07% | 12.36x | 4.3 | 2026-11-28T23:03:12.779697+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 5 | VVV/USD | 25.965 | 53.675 | 40.073 | +0.84% | -0.28% | 4.14x | 9.2 | 2026-11-28T23:03:12.779697+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.659 | 431.66 | +0.75% | 1.44x |
| 2 | NIGHT/USD | 79.543 | 0.05249 | +0.27% | 1.17x |
| 3 | SENT/USD | 69.703 | 0.02516 | +1.25% | 0.52x |
| 4 | BCH/USD | 48.993 | 211.39 | +0.07% | 12.36x |
| 5 | VVV/USD | 40.073 | 25.965 | -0.28% | 4.14x |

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

- Persisted scans: 2218; predictions: 19553; observations: 1343212.
- Matured sampled outcomes across 1/6/24/48h: 48101; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46199365701 · **Generation:** 2218 · **Legacy run:** 46199365701
**Main quote time:** 2026-11-28T23:03:16.985526+00:00 · **Legacy report time:** 2026-11-28T23:04:11.373240+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 431.66 | 98.76 | +0.75% | 1.44x | STRONG 99/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05249 | 82.57 | +0.27% | 1.17x | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | SENT/USD | 0.02516 | 71.18 | +1.25% | 0.52x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 4 | BCH/USD ⭐ | 211.39 | 64.32 | +0.07% | 12.36x | STRONG 87/100 | HIGH 60/100 | Watch |
| 5 | VVV/USD | 25.965 | 53.67 | -0.28% | 4.14x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 431.07 | 88.98 | +0.75% | 1.44x | 17032 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.0525 | 84.68 | +0.27% | 1.17x | 16455 | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | BCH/USD ⭐ | 211.65 | 64.08 | +0.07% | 12.36x | 2467 | STRONG 87/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XMR/USD, NIGHT/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
