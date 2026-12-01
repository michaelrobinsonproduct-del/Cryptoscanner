# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T16:32:55.741233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46691809805
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7a6d630764eea2107417dd2707b8f5fbfc7007bc (atomic ledger/results publication)
**Ledger generation:** 2610 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.00097785 | 75.807 | 64.348 | +9.82% | +0.83% | 1.73x | 31.6 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2394 | 72.781 | 75.109 | +3.25% | -0.07% | 0.80x | 5.3 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1684 | 72.207 | 62.655 | +1.23% | -0.26% | 2.09x | 2.0 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.1259 | 71.279 | 62.811 | +1.44% | -0.04% | 1.86x | 1.3 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6803 | 69.932 | 65.141 | +1.66% | +0.00% | 1.48x | 2.9 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1086 | 66.470 | 73.400 | +4.62% | -0.46% | 0.54x | 18.5 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.9532 | 65.709 | 63.143 | +1.20% | +0.02% | 1.25x | 0.5 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002912 | 65.243 | 77.080 | +3.89% | -0.48% | 0.06x | 10.3 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XTEN/USD | 0.143 | 64.801 | 78.734 | +7.60% | -1.79% | 0.50x | 42.2 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | XBT/USD | 60558 | 63.422 | 66.984 | +1.71% | -0.30% | 0.79x | 0.0 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TAO/USD | 185.7727 | 61.493 | 63.191 | +1.66% | -0.03% | 0.84x | 6.9 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SOL/USD | 73.17 | 60.470 | 60.883 | +0.94% | +0.01% | 0.95x | 1.4 | 2026-12-01T16:32:48.716961+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 78.734 | 0.143 | -1.79% | 0.50x |
| 2 | PUMP/USD | 77.080 | 0.002912 | -0.48% | 0.06x |
| 3 | NEAR/USD | 75.109 | 3.2394 | -0.07% | 0.80x |
| 4 | ENA/USD | 73.400 | 0.1086 | -0.46% | 0.54x |
| 5 | XBT/USD | 66.984 | 60558 | -0.30% | 0.79x |
| 6 | SUI/USD | 65.141 | 0.6803 | +0.00% | 1.48x |
| 7 | AKE/USD | 64.348 | 0.00097785 | +0.83% | 1.73x |
| 8 | TAO/USD | 63.191 | 185.7727 | -0.03% | 0.84x |
| 9 | XRP/USD | 63.143 | 0.9532 | +0.02% | 1.25x |
| 10 | XLM/USD | 62.811 | 0.1259 | -0.04% | 1.86x |
| 11 | ETH/USD | 62.655 | 1684 | -0.26% | 2.09x |
| 12 | SOL/USD | 60.883 | 73.17 | +0.01% | 0.95x |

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

- Persisted scans: 2610; predictions: 23516; observations: 1582046.
- Matured sampled outcomes across 1/6/24/48h: 62603; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46691809805 · **Generation:** 2610 · **Legacy run:** 46691809805
**Main quote time:** 2026-12-01T16:32:55.741233+00:00 · **Legacy report time:** 2026-12-01T16:34:04.832878+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00097785 | 75.81 | +0.83% | 1.73x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 2 | NEAR/USD | 3.2394 | 72.78 | -0.07% | 0.80x | WEAK 41/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD | 1684 | 72.21 | -0.26% | 2.09x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.1259 | 71.28 | -0.04% | 1.86x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.6803 | 69.93 | +0.00% | 1.48x | STRONG 70/100 | HIGH 55/100 | Watch |
| 6 | ENA/USD | 0.1086 | 66.47 | -0.46% | 0.54x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | XRP/USD | 0.9532 | 65.71 | +0.02% | 1.25x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | PUMP/USD | 0.002912 | 65.24 | -0.48% | 0.06x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XTEN/USD | 0.143 | 64.80 | -1.79% | 0.50x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 10 | XBT/USD | 60558 | 63.42 | -0.30% | 0.79x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | TAO/USD | 185.7727 | 61.49 | -0.03% | 0.84x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | SOL/USD | 73.17 | 60.47 | +0.01% | 0.95x | MODERATE 50/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00096468 | 78.45 | +0.83% | 1.73x | 6154 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | SPACE/USD | 0.006128 | 74.84 | +0.18% | 3.94x | 4759 | STRONG 82/100 | HIGH 60/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
