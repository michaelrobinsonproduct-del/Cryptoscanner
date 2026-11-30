# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:04:21.069282+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46326245349
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 519e6458de4fed2839f1b43caf173fb56f20bc36 (atomic ledger/results publication)
**Ledger generation:** 2371 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.483e-06 | 62.020 | 45.553 | +0.35% | +0.38% | 2.46x | 5.7 | 2026-11-30T00:04:15.991411+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | FUN/USD | 0.01138 | 36.641 | 29.286 | +0.80% | -0.70% | 2.09x | 17.6 | 2026-11-30T00:04:15.991411+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.49632 | 36.531 | 30.328 | +0.29% | +0.13% | 1.55x | 6.9 | 2026-11-30T00:04:15.991411+00:00 | Not calibrated | MODERATE 53/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 45.553 | 3.483e-06 | +0.38% | 2.46x |
| 2 | ASTER/USD | 30.328 | 0.49632 | +0.13% | 1.55x |
| 3 | FUN/USD | 29.286 | 0.01138 | -0.70% | 2.09x |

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

- Persisted scans: 2371; predictions: 20825; observations: 1436353.
- Matured sampled outcomes across 1/6/24/48h: 53272; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46326245349 · **Generation:** 2371 · **Legacy run:** 46326245349
**Main quote time:** 2026-11-30T00:04:21.069282+00:00 · **Legacy report time:** 2026-11-30T00:05:20.303873+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.483e-06 | 62.02 | +0.38% | 2.46x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD | 0.01138 | 36.64 | -0.70% | 2.09x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 3 | ASTER/USD | 0.49632 | 36.53 | +0.13% | 1.55x | MODERATE 53/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.96 | 53.99 | +1.01% | 1.13x | 20115 | MODERATE 62/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.484e-06 | 50.23 | +0.87% | 5.77x | 7911 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 185.482 | 49.62 | +0.54% | 2.94x | 7718 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD | 0.002666 | 37.31 | +0.57% | 3.91x | 3631 | STRONG 74/100 | HIGH 60/100 | Watch |
| 5 | CRV/USD | 0.16996 | 30.02 | +0.72% | 1.08x | 5855 | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
