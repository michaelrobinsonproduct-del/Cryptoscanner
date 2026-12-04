# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T11:24:42.489142+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47324182298
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9b98f4917c43837fd5d885202f11162cbb692516 (atomic ledger/results publication)
**Ledger generation:** 2991 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10344 | 93.669 | 90.811 | +10.08% | +1.90% | 0.34x | 18.4 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.02226 | 58.477 | 62.479 | +11.13% | -1.00% | 1.10x | 40.7 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | STABLE/USD | 0.02332 | 54.046 | 57.794 | +7.71% | +0.74% | 0.25x | 38.6 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 42/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 2.8165 | 48.807 | 59.653 | +9.84% | -1.53% | 0.68x | 37.9 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 14/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | BASED/USD | 0.04278 | 44.149 | 51.347 | +4.44% | -0.60% | 0.58x | 21.1 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 17/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.04609 | 32.025 | 37.242 | +0.83% | +0.33% | 0.31x | 4.3 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | KNTQ/USD | 0.21258 | 31.788 | 40.528 | +1.70% | -0.06% | 0.15x | 9.4 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | SPACE/USD | 0.00615 | 20.609 | 32.801 | +0.57% | -0.89% | 0.22x | 4.9 | 2026-12-04T11:24:37.734669+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.811 | 0.10344 | +1.90% | 0.34x |
| 2 | FIGHT/USD | 62.479 | 0.02226 | -1.00% | 1.10x |
| 3 | PIEVERSE/USD | 59.653 | 2.8165 | -1.53% | 0.68x |
| 4 | STABLE/USD | 57.794 | 0.02332 | +0.74% | 0.25x |
| 5 | BASED/USD | 51.347 | 0.04278 | -0.60% | 0.58x |
| 6 | KNTQ/USD | 40.528 | 0.21258 | -0.06% | 0.15x |
| 7 | XPL/USD | 37.242 | 0.04609 | +0.33% | 0.31x |
| 8 | SPACE/USD | 32.801 | 0.00615 | -0.89% | 0.22x |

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

- Persisted scans: 2991; predictions: 27281; observations: 1814480.
- Matured sampled outcomes across 1/6/24/48h: 75089; gap abstentions: 29815. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47324182298 · **Generation:** 2991 · **Legacy run:** 47324182298
**Main quote time:** 2026-12-04T11:24:42.489142+00:00 · **Legacy report time:** 2026-12-04T11:25:36.275357+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10344 | 93.67 | +1.90% | 0.34x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 2 | FIGHT/USD | 0.02226 | 58.48 | -1.00% | 1.10x | WEAK 24/100 | EXTREME 94/100 | Do nothing |
| 3 | STABLE/USD | 0.02332 | 54.05 | +0.74% | 0.25x | WEAK 42/100 | EXTREME 87/100 | Do nothing |
| 4 | PIEVERSE/USD | 2.8165 | 48.81 | -1.53% | 0.68x | WEAK 14/100 | EXTREME 97/100 | Do nothing |
| 5 | BASED/USD | 0.04278 | 44.15 | -0.60% | 0.58x | WEAK 17/100 | EXTREME 100/100 | Do nothing |
| 6 | XPL/USD | 0.04609 | 32.03 | +0.33% | 0.31x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 7 | KNTQ/USD | 0.21258 | 31.79 | -0.06% | 0.15x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | SPACE/USD | 0.00615 | 20.61 | -0.89% | 0.22x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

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
