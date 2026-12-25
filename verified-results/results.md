# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T09:17:17.015273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51760599552
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f52f4e4b19d37268a395af6bf9fda750487a5edd (atomic ledger/results publication)
**Ledger generation:** 5363 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03903 | 85.399 | 90.301 | +7.49% | +0.05% | 0.48x | 5.1 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 50005.5 | 80.873 | 66.696 | +1.67% | -0.16% | 7.68x | 0.0 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0505719 | 73.812 | 60.111 | +0.79% | -0.26% | 4.13x | 0.9 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08452 | 71.749 | 53.594 | +2.45% | +0.63% | 4.22x | 1.2 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XLM/USD | 0.120356 | 63.482 | 52.389 | +0.41% | -0.09% | 2.16x | 1.9 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.68649 | 62.012 | 60.843 | +4.29% | +0.13% | 1.05x | 24.5 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ETH/USD | 1592.92 | 61.759 | 69.553 | +2.08% | -0.04% | 0.24x | 0.1 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5937 | 61.185 | 66.639 | +1.78% | -0.25% | 0.58x | 1.7 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2772 | 60.112 | 62.937 | +1.45% | -0.77% | 1.10x | 4.4 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | CAP/USD | 0.0974 | 57.022 | 45.882 | +1.62% | -0.26% | 2.25x | 1.2 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SOL/USD | 61.82 | 55.257 | 61.398 | +1.03% | -0.29% | 0.53x | 1.6 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.81789 | 52.788 | 61.007 | +0.92% | -0.30% | 0.33x | 0.9 | 2026-12-25T09:17:09.379526+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.301 | 0.03903 | +0.05% | 0.48x |
| 2 | ETH/USD | 69.553 | 1592.92 | -0.04% | 0.24x |
| 3 | XBT/USD | 66.696 | 50005.5 | -0.16% | 7.68x |
| 4 | SUI/USD | 66.639 | 0.5937 | -0.25% | 0.58x |
| 5 | NEAR/USD | 62.937 | 2.2772 | -0.77% | 1.10x |
| 6 | SOL/USD | 61.398 | 61.82 | -0.29% | 0.53x |
| 7 | XRP/USD | 61.007 | 0.81789 | -0.30% | 0.33x |
| 8 | DGAI/USD | 60.843 | 0.68649 | +0.13% | 1.05x |
| 9 | XDG/USD | 60.111 | 0.0505719 | -0.26% | 4.13x |
| 10 | CC/USD | 53.594 | 0.08452 | +0.63% | 4.22x |
| 11 | XLM/USD | 52.389 | 0.120356 | -0.09% | 2.16x |
| 12 | CAP/USD | 45.882 | 0.0974 | -0.26% | 2.25x |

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

- Persisted scans: 5363; predictions: 52054; observations: 3238699.
- Matured sampled outcomes across 1/6/24/48h: 154850; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51760599552 · **Generation:** 5363 · **Legacy run:** 51760599552
**Main quote time:** 2026-12-25T09:17:17.015273+00:00 · **Legacy report time:** 2026-12-25T09:17:45.680665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03903 | 85.40 | +0.05% | 0.48x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD | 50005.5 | 80.87 | -0.16% | 7.68x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0505719 | 73.81 | -0.26% | 4.13x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.08452 | 71.75 | +0.63% | 4.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XLM/USD | 0.120356 | 63.48 | -0.09% | 2.16x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.68649 | 62.01 | +0.13% | 1.05x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 7 | ETH/USD | 1592.92 | 61.76 | -0.04% | 0.24x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | SUI/USD | 0.5937 | 61.18 | -0.25% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.2772 | 60.11 | -0.77% | 1.10x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | CAP/USD | 0.0974 | 57.02 | -0.26% | 2.25x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 11 | SOL/USD | 61.82 | 55.26 | -0.29% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XRP/USD | 0.81789 | 52.79 | -0.30% | 0.33x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.68594 | 78.41 | +0.13% | 1.05x | 43360 | MODERATE 69/100 | HIGH 68/100 | Watch |
| 2 | CC/USD ⭐ | 0.08453 | 75.92 | +0.63% | 4.22x | 7181 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
