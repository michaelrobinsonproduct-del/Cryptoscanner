# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T12:50:28.954341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47521263005
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ec04aea68afbc620d857a95ec9a9a3417fd19ad8 (atomic ledger/results publication)
**Ledger generation:** 3126 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.35732 | 67.746 | 66.039 | +4.96% | -2.15% | 2.25x | 16.8 | 2026-12-05T12:50:26.501201+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04151 | 55.994 | 47.094 | +3.77% | -1.22% | 2.93x | 29.0 | 2026-12-05T12:50:26.501201+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | TON/USD | 0.698 | 41.679 | 43.717 | +1.60% | -1.56% | 1.58x | 14.3 | 2026-12-05T12:50:26.501201+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | PI/USD | 0.04573 | 27.564 | 30.671 | +0.46% | -1.06% | 1.22x | 6.6 | 2026-12-05T12:50:26.501201+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 66.039 | 0.35732 | -2.15% | 2.25x |
| 2 | SKY/USD | 47.094 | 0.04151 | -1.22% | 2.93x |
| 3 | TON/USD | 43.717 | 0.698 | -1.56% | 1.58x |
| 4 | PI/USD | 30.671 | 0.04573 | -1.06% | 1.22x |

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

- Persisted scans: 3126; predictions: 28497; observations: 1895828.
- Matured sampled outcomes across 1/6/24/48h: 78768; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47521263005 · **Generation:** 3126 · **Legacy run:** 47521263005
**Main quote time:** 2026-12-05T12:50:28.954341+00:00 · **Legacy report time:** 2026-12-05T12:50:54.205344+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.35732 | 67.75 | -2.15% | 2.25x | MODERATE 59/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | SKY/USD | 0.04151 | 55.99 | -1.22% | 2.93x | MODERATE 48/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | TON/USD | 0.698 | 41.68 | -1.56% | 1.58x | WEAK 36/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | PI/USD | 0.04573 | 27.56 | -1.06% | 1.22x | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing |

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
