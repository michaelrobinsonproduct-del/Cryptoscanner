# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T07:39:29.278170+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47290314676
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a7a951ff680288d7e72659082376dd677a0b059f (atomic ledger/results publication)
**Ledger generation:** 2969 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09783 | 79.264 | 78.645 | +4.11% | +1.08% | 0.52x | 10.2 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.6379 | 48.570 | 32.669 | +2.88% | +2.18% | 1.50x | 40.7 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | STABLE/USD | 0.02332 | 42.368 | 55.396 | +7.71% | -1.11% | 0.25x | 43.0 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | WIF/USD | 0.1381 | 33.495 | 41.072 | +2.30% | +0.00% | 0.24x | 14.5 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.8251 | 29.372 | 38.014 | +0.81% | -0.11% | 0.19x | 19.4 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | SPX/USD | 0.2667 | 19.511 | 25.330 | +0.26% | +0.26% | 0.29x | 22.5 | 2026-12-04T07:39:24.471271+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 78.645 | 0.09783 | +1.08% | 0.52x |
| 2 | STABLE/USD | 55.396 | 0.02332 | -1.11% | 0.25x |
| 3 | WIF/USD | 41.072 | 0.1381 | +0.00% | 0.24x |
| 4 | TRUMP/USD | 38.014 | 0.8251 | -0.11% | 0.19x |
| 5 | PIEVERSE/USD | 32.669 | 2.6379 | +2.18% | 1.50x |
| 6 | SPX/USD | 25.330 | 0.2667 | +0.26% | 0.29x |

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

- Persisted scans: 2969; predictions: 27126; observations: 1801082.
- Matured sampled outcomes across 1/6/24/48h: 74663; gap abstentions: 29596. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47290314676 · **Generation:** 2969 · **Legacy run:** 47290314676
**Main quote time:** 2026-12-04T07:39:29.278170+00:00 · **Legacy report time:** 2026-12-04T07:40:20.388572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09783 | 79.26 | +1.08% | 0.52x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.6379 | 48.57 | +2.18% | 1.50x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 3 | STABLE/USD | 0.02332 | 42.37 | -1.11% | 0.25x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 4 | WIF/USD | 0.1381 | 33.50 | +0.00% | 0.24x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | TRUMP/USD | 0.8251 | 29.37 | -0.11% | 0.19x | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | SPX/USD | 0.2667 | 19.51 | +0.26% | 0.29x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.6379 | 59.07 | +2.25% | 1.53x | 1672 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 2 | FLR/USD | 0.004438 | 29.21 | +0.20% | 1.17x | 3999 | WEAK 40/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
