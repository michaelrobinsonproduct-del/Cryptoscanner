# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T07:38:22.005665+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46238630295
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fda220e50f08b4f0b5a1ebbbd7e941d3c354f4bc (atomic ledger/results publication)
**Ledger generation:** 2271 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05637 | 107.363 | 97.336 | +7.05% | +1.06% | 1.48x | 5.3 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TREAD/USD | 1.3729 | 105.315 | 73.254 | +7.32% | +3.41% | 7.45x | 6.6 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 3 | LINK/USD | 9.28689 | 73.162 | 61.277 | +2.73% | +0.60% | 1.89x | 2.9 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1651.24 | 68.961 | 57.173 | +0.31% | +0.25% | 2.05x | 0.1 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SENT/USD | 0.02594 | 68.419 | 49.237 | +2.89% | +0.84% | 4.03x | 4.2 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.04 | 64.322 | 57.778 | +0.51% | +0.56% | 1.38x | 1.6 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 70.92 | 53.024 | 58.665 | +0.62% | +0.34% | 0.27x | 1.4 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.300343 | 28.373 | 35.707 | +0.29% | -0.01% | 0.27x | 1.3 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | PIEVERSE/USD | 3.9089 | 18.726 | 30.845 | +1.82% | -0.91% | 0.24x | 35.9 | 2026-11-29T07:38:16.454328+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.336 | 0.05637 | +1.06% | 1.48x |
| 2 | TREAD/USD | 73.254 | 1.3729 | +3.41% | 7.45x |
| 3 | LINK/USD | 61.277 | 9.28689 | +0.60% | 1.89x |
| 4 | SOL/USD | 58.665 | 70.92 | +0.34% | 0.27x |
| 5 | HYPE/USD | 57.778 | 63.04 | +0.56% | 1.38x |
| 6 | ETH/USD | 57.173 | 1651.24 | +0.25% | 2.05x |
| 7 | SENT/USD | 49.237 | 0.02594 | +0.84% | 4.03x |
| 8 | TRX/USD | 35.707 | 0.300343 | -0.01% | 0.27x |
| 9 | PIEVERSE/USD | 30.845 | 3.9089 | -0.91% | 0.24x |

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

- Persisted scans: 2271; predictions: 19922; observations: 1375453.
- Matured sampled outcomes across 1/6/24/48h: 49837; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46238630295 · **Generation:** 2271 · **Legacy run:** 46238630295
**Main quote time:** 2026-11-29T07:38:22.005665+00:00 · **Legacy report time:** 2026-11-29T07:39:12.583829+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05637 | 107.36 | +1.06% | 1.48x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TREAD/USD ⭐ | 1.3729 | 105.32 | +3.41% | 7.45x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 3 | LINK/USD ⭐ | 9.28689 | 73.16 | +0.60% | 1.89x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1651.24 | 68.96 | +0.25% | 2.05x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | SENT/USD ⭐ | 0.02594 | 68.42 | +0.84% | 4.03x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 63.04 | 64.32 | +0.56% | 1.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 70.92 | 53.02 | +0.34% | 0.27x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.300343 | 28.37 | -0.01% | 0.27x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | PIEVERSE/USD | 3.9089 | 18.73 | -0.91% | 0.24x | WEAK 0/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05645 | 90.07 | +1.06% | 1.48x | 23665 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TREAD/USD ⭐ | 1.3729 | 88.79 | +3.41% | 7.45x | 2648 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 3 | LINK/USD ⭐ | 9.28666 | 75.23 | +0.60% | 1.89x | 4733 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.02594 | 75.13 | +0.84% | 4.03x | 4911 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1651.71 | 60.97 | +0.25% | 2.05x | 26189 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 63.15 | 60.23 | +0.56% | 1.38x | 10260 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, TREAD/USD, LINK/USD, ETH/USD, SENT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
