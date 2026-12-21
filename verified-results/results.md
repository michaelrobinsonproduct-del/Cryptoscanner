# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:53:03.787699+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50873452199
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99c163334516626456aca22eae22983dcc0780b6 (atomic ledger/results publication)
**Ledger generation:** 4912 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00863 | 62.653 | 64.255 | +7.61% | +0.47% | 0.61x | 23.2 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 2 | GEN/USD | 0.0278 | 61.413 | 63.976 | +9.36% | -0.11% | 0.80x | 28.9 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64875 | 56.847 | 41.778 | +0.37% | +0.01% | 56.12x | 1.8 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04625 | 51.080 | 55.651 | +3.75% | -0.47% | 0.78x | 6.5 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07663 | 49.168 | 35.145 | +0.68% | -0.20% | 4.69x | 3.9 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.7815 | 32.408 | 14.546 | +0.37% | +0.57% | 5.36x | 42.9 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003498 | 31.854 | 27.796 | +0.78% | +0.00% | 1.41x | 17.2 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | CAP/USD | 0.092584 | 29.308 | 37.344 | +0.92% | -0.25% | 0.32x | 0.1 | 2026-12-21T18:52:58.729292+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 64.255 | 0.00863 | +0.47% | 0.61x |
| 2 | GEN/USD | 63.976 | 0.0278 | -0.11% | 0.80x |
| 3 | SKY/USD | 55.651 | 0.04625 | -0.47% | 0.78x |
| 4 | AUD/USD | 41.778 | 0.64875 | +0.01% | 56.12x |
| 5 | CAP/USD | 37.344 | 0.092584 | -0.25% | 0.32x |
| 6 | CC/USD | 35.145 | 0.07663 | -0.20% | 4.69x |
| 7 | BILL/USD | 27.796 | 0.003498 | +0.00% | 1.41x |
| 8 | PIEVERSE/USD | 14.546 | 3.7815 | +0.57% | 5.36x |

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

- Persisted scans: 4912; predictions: 47991; observations: 2967968.
- Matured sampled outcomes across 1/6/24/48h: 141314; gap abstentions: 47978. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50873452199 · **Generation:** 4912 · **Legacy run:** 50873452199
**Main quote time:** 2026-12-21T18:53:03.787699+00:00 · **Legacy report time:** 2026-12-21T18:53:41.076638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00863 | 62.65 | +0.47% | 0.61x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 2 | GEN/USD | 0.0278 | 61.41 | -0.11% | 0.80x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 3 | AUD/USD | 0.64875 | 56.85 | +0.01% | 56.12x | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.04625 | 51.08 | -0.47% | 0.78x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | CC/USD | 0.07663 | 49.17 | -0.20% | 4.69x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 6 | PIEVERSE/USD ⭐ | 3.7815 | 32.41 | +0.57% | 5.36x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 7 | BILL/USD | 0.003498 | 31.85 | +0.00% | 1.41x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 8 | CAP/USD | 0.092584 | 29.31 | -0.25% | 0.32x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.7815 | 38.17 | +0.57% | 5.36x | 3134 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
