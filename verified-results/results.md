# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:02:23.945993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50863994844
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81dbb46c714707e5e682925510c199e17f0c5ada (atomic ledger/results publication)
**Ledger generation:** 4907 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3235 | 57.162 | 52.537 | +3.72% | +0.28% | 1.32x | 9.3 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04575 | 50.526 | 49.684 | +2.62% | +0.95% | 0.61x | 2.2 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64878 | 48.093 | 40.340 | +0.37% | -0.00% | 1.78x | 0.9 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PROS/USD | 0.671 | 26.759 | 26.878 | +0.54% | +0.39% | 0.79x | 17.9 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CAP/USD | 0.093097 | 25.546 | 32.011 | +1.48% | +0.04% | 0.34x | 18.6 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | XCN/USD | 0.002562 | 23.851 | 29.402 | +0.39% | -0.27% | 0.58x | 11.7 | 2026-12-21T18:02:20.035630+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 52.537 | 0.3235 | +0.28% | 1.32x |
| 2 | SKY/USD | 49.684 | 0.04575 | +0.95% | 0.61x |
| 3 | AUD/USD | 40.340 | 0.64878 | -0.00% | 1.78x |
| 4 | CAP/USD | 32.011 | 0.093097 | +0.04% | 0.34x |
| 5 | XCN/USD | 29.402 | 0.002562 | -0.27% | 0.58x |
| 6 | PROS/USD | 26.878 | 0.671 | +0.39% | 0.79x |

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

- Persisted scans: 4907; predictions: 47959; observations: 2964948.
- Matured sampled outcomes across 1/6/24/48h: 141264; gap abstentions: 47874. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50863994844 · **Generation:** 4907 · **Legacy run:** 50863994844
**Main quote time:** 2026-12-21T18:02:23.945993+00:00 · **Legacy report time:** 2026-12-21T18:03:11.814500+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3235 | 57.16 | +0.28% | 1.32x | STRONG 84/100 | HIGH 67/100 | Watch |
| 2 | SKY/USD | 0.04575 | 50.53 | +0.95% | 0.61x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 3 | AUD/USD | 0.64878 | 48.09 | -0.00% | 1.78x | WEAK 44/100 | HIGH 61/100 | Watch |
| 4 | PROS/USD | 0.671 | 26.76 | +0.39% | 0.79x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 5 | CAP/USD | 0.093097 | 25.55 | +0.04% | 0.34x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 6 | XCN/USD | 0.002562 | 23.85 | -0.27% | 0.58x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00894 | 80.48 | +9.98% | 1.49x | 2670 | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 2 | ENSO/USD ⭐ | 0.3233 | 68.68 | +0.28% | 1.32x | 3485 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ENSO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
