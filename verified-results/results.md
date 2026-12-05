# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T12:25:30.435173+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47519035827
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 16c7680ac21531a83caf191b5a01845a201ab2b4 (atomic ledger/results publication)
**Ledger generation:** 3124 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.592 | 71.077 | 78.966 | +4.50% | -0.49% | 0.46x | 15.1 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | BILL/USD | 0.003428 | 64.846 | 66.024 | +7.80% | -0.95% | 1.36x | 23.4 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.36124 | 64.297 | 74.325 | +6.11% | -1.25% | 0.62x | 16.4 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | TON/USD | 0.708 | 54.925 | 46.880 | +3.06% | -1.39% | 4.28x | 28.3 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | XLM/USD | 0.104535 | 48.898 | 53.310 | +0.76% | -1.05% | 1.08x | 14.1 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | CT/USD | 0.1323 | 45.647 | 61.387 | +6.61% | -1.27% | 0.06x | 30.3 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 18/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | SKY/USD | 0.04189 | 43.562 | 57.457 | +4.72% | -1.25% | 0.23x | 21.5 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 17/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | PI/USD | 0.04594 | 30.927 | 30.619 | +0.92% | -1.37% | 1.72x | 13.1 | 2026-12-05T12:25:26.749486+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.966 | 22.592 | -0.49% | 0.46x |
| 2 | ASTER/USD | 74.325 | 0.36124 | -1.25% | 0.62x |
| 3 | BILL/USD | 66.024 | 0.003428 | -0.95% | 1.36x |
| 4 | CT/USD | 61.387 | 0.1323 | -1.27% | 0.06x |
| 5 | SKY/USD | 57.457 | 0.04189 | -1.25% | 0.23x |
| 6 | XLM/USD | 53.310 | 0.104535 | -1.05% | 1.08x |
| 7 | TON/USD | 46.880 | 0.708 | -1.39% | 4.28x |
| 8 | PI/USD | 30.619 | 0.04594 | -1.37% | 1.72x |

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

- Persisted scans: 3124; predictions: 28483; observations: 1894614.
- Matured sampled outcomes across 1/6/24/48h: 78693; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47519035827 · **Generation:** 3124 · **Legacy run:** 47519035827
**Main quote time:** 2026-12-05T12:25:30.435173+00:00 · **Legacy report time:** 2026-12-05T12:26:04.307705+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.592 | 71.08 | -0.49% | 0.46x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 2 | BILL/USD | 0.003428 | 64.85 | -0.95% | 1.36x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 3 | ASTER/USD | 0.36124 | 64.30 | -1.25% | 0.62x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 4 | TON/USD | 0.708 | 54.93 | -1.39% | 4.28x | MODERATE 47/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | XLM/USD | 0.104535 | 48.90 | -1.05% | 1.08x | WEAK 29/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | CT/USD | 0.1323 | 45.65 | -1.27% | 0.06x | WEAK 18/100 | EXTREME 100/100 | Do nothing |
| 7 | SKY/USD | 0.04189 | 43.56 | -1.25% | 0.23x | WEAK 17/100 | EXTREME 97/100 | Do nothing |
| 8 | PI/USD | 0.04594 | 30.93 | -1.37% | 1.72x | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
