# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T01:02:36.386019+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50703927478
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ea6423c5df366739184592f9f02c254d9da046a (atomic ledger/results publication)
**Ledger generation:** 4831 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10844 | 58.994 | 63.623 | +2.02% | +0.53% | 0.27x | 11.1 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08159 | 52.831 | 31.378 | +2.10% | +1.29% | 3.98x | 38.1 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PAXG/USD | 3661.55 | 48.541 | 33.690 | +0.33% | -0.03% | 15.26x | 3.7 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.794 | 46.933 | 35.114 | +0.70% | -0.64% | 8.22x | 7.6 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 5 | GEN/USD | 0.02673 | 36.429 | 51.754 | +5.15% | -5.80% | 1.97x | 33.7 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1538 | 30.386 | 31.477 | +0.39% | +0.07% | 0.86x | 6.5 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | WEAK 35/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ZBCN/USD | 0.001449 | 25.421 | 20.240 | +0.98% | +1.26% | 0.89x | 34.6 | 2026-12-21T01:02:32.927232+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 63.623 | 0.10844 | +0.53% | 0.27x |
| 2 | GEN/USD | 51.754 | 0.02673 | -5.80% | 1.97x |
| 3 | PIEVERSE/USD | 35.114 | 3.794 | -0.64% | 8.22x |
| 4 | PAXG/USD | 33.690 | 3661.55 | -0.03% | 15.26x |
| 5 | PONS/USD | 31.477 | 0.1538 | +0.07% | 0.86x |
| 6 | TRUST/USD | 31.378 | 0.08159 | +1.29% | 3.98x |
| 7 | ZBCN/USD | 20.240 | 0.001449 | +1.26% | 0.89x |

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

- Persisted scans: 4831; predictions: 47505; observations: 2919045.
- Matured sampled outcomes across 1/6/24/48h: 140562; gap abstentions: 46225. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50703927478 · **Generation:** 4831 · **Legacy run:** 50703927478
**Main quote time:** 2026-12-21T01:02:36.386019+00:00 · **Legacy report time:** 2026-12-21T01:03:19.318021+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10844 | 58.99 | +0.53% | 0.27x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.08159 | 52.83 | +1.29% | 3.98x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 3 | PAXG/USD | 3661.55 | 48.54 | -0.03% | 15.26x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 4 | PIEVERSE/USD | 3.794 | 46.93 | -0.64% | 8.22x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 5 | GEN/USD | 0.02673 | 36.43 | -5.80% | 1.97x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PONS/USD | 0.1538 | 30.39 | +0.07% | 0.86x | WEAK 35/100 | HIGH 67/100 | Watch |
| 7 | ZBCN/USD | 0.001449 | 25.42 | +1.26% | 0.89x | WEAK 33/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08142 | 59.97 | +1.29% | 3.98x | 3747 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
