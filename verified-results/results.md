# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T22:07:58.822486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50910141535
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4fd21a9bb1e076c896da41e36e7b8232502ac633 (atomic ledger/results publication)
**Ledger generation:** 4931 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00863 | 76.515 | 70.187 | +7.61% | -0.12% | 1.69x | 11.6 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | AUD/USD | 0.64896 | 58.379 | 43.804 | +0.40% | -0.05% | 2.48x | 1.2 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.078 | 50.295 | 47.724 | +2.48% | +0.13% | 1.19x | 6.4 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DRIFT/USD | 0.005997 | 45.541 | 32.529 | +1.63% | -0.40% | 4.40x | 20.0 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | WEAK 43/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 3.8465 | 44.017 | 42.992 | +2.09% | +0.27% | 0.97x | 9.9 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CAP/USD | 0.093065 | 33.673 | 33.157 | +1.44% | +0.26% | 0.92x | 15.8 | 2026-12-21T22:07:54.266788+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.187 | 0.00863 | -0.12% | 1.69x |
| 2 | CC/USD | 47.724 | 0.078 | +0.13% | 1.19x |
| 3 | AUD/USD | 43.804 | 0.64896 | -0.05% | 2.48x |
| 4 | PIEVERSE/USD | 42.992 | 3.8465 | +0.27% | 0.97x |
| 5 | CAP/USD | 33.157 | 0.093065 | +0.26% | 0.92x |
| 6 | DRIFT/USD | 32.529 | 0.005997 | -0.40% | 4.40x |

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

- Persisted scans: 4931; predictions: 48090; observations: 2979440.
- Matured sampled outcomes across 1/6/24/48h: 141509; gap abstentions: 48299. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50910141535 · **Generation:** 4931 · **Legacy run:** 50910141535
**Main quote time:** 2026-12-21T22:07:58.822486+00:00 · **Legacy report time:** 2026-12-21T22:08:46.120982+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00863 | 76.51 | -0.12% | 1.69x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 2 | AUD/USD | 0.64896 | 58.38 | -0.05% | 2.48x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | CC/USD ⭐ | 0.078 | 50.30 | +0.13% | 1.19x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 4 | DRIFT/USD | 0.005997 | 45.54 | -0.40% | 4.40x | WEAK 43/100 | EXTREME 85/100 | Do nothing |
| 5 | PIEVERSE/USD | 3.8465 | 44.02 | +0.27% | 0.97x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | CAP/USD | 0.093065 | 33.67 | +0.26% | 0.92x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.078 | 62.40 | +0.13% | 1.19x | 3330 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
