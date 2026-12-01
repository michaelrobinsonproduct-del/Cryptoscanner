# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T22:32:52.008201+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46760277116
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 94266347de1e67a783e4421e0dd1972b3796da7b (atomic ledger/results publication)
**Ledger generation:** 2646 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1065 | 79.230 | 64.698 | +2.60% | -0.09% | 5.07x | 9.4 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XTEN/USD | 0.1428 | 67.135 | 68.244 | +7.45% | +0.71% | 0.54x | 42.2 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | NEAR/USD | 3.218 | 67.133 | 71.251 | +2.57% | -0.24% | 0.71x | 3.4 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.95224 | 61.508 | 62.639 | +1.10% | -0.11% | 0.94x | 0.1 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ASTER/USD | 0.48547 | 59.372 | 44.701 | +1.77% | -0.07% | 20.84x | 2.5 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XBT/USD | 60172.6 | 56.783 | 62.453 | +1.07% | -0.04% | 0.45x | 0.0 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1673.2 | 56.680 | 59.060 | +0.58% | -0.02% | 0.77x | 0.1 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | AUD/USD | 0.66296 | 55.093 | 40.357 | +0.27% | -0.05% | 2.74x | 0.9 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.124516 | 53.028 | 52.641 | +0.32% | -0.26% | 1.17x | 1.7 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 72.95 | 52.556 | 58.757 | +0.63% | -0.12% | 0.44x | 1.4 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.6746 | 49.865 | 59.907 | +0.81% | -0.18% | 0.08x | 1.5 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 568.42 | 48.755 | 54.535 | +2.66% | -0.09% | 0.47x | 1.6 | 2026-12-01T22:32:43.470000+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 71.251 | 3.218 | -0.24% | 0.71x |
| 2 | XTEN/USD | 68.244 | 0.1428 | +0.71% | 0.54x |
| 3 | ENA/USD | 64.698 | 0.1065 | -0.09% | 5.07x |
| 4 | XRP/USD | 62.639 | 0.95224 | -0.11% | 0.94x |
| 5 | XBT/USD | 62.453 | 60172.6 | -0.04% | 0.45x |
| 6 | SUI/USD | 59.907 | 0.6746 | -0.18% | 0.08x |
| 7 | ETH/USD | 59.060 | 1673.2 | -0.02% | 0.77x |
| 8 | SOL/USD | 58.757 | 72.95 | -0.12% | 0.44x |
| 9 | BNB/USD | 54.535 | 568.42 | -0.09% | 0.47x |
| 10 | XLM/USD | 52.641 | 0.124516 | -0.26% | 1.17x |
| 11 | ASTER/USD | 44.701 | 0.48547 | -0.07% | 20.84x |
| 12 | AUD/USD | 40.357 | 0.66296 | -0.05% | 2.74x |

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

- Persisted scans: 2646; predictions: 23948; observations: 1604042.
- Matured sampled outcomes across 1/6/24/48h: 64251; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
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

**Writer:** 46760277116 · **Generation:** 2646 · **Legacy run:** 46760277116
**Main quote time:** 2026-12-01T22:32:52.008201+00:00 · **Legacy report time:** 2026-12-01T22:33:51.419230+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1065 | 79.23 | -0.09% | 5.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XTEN/USD | 0.1428 | 67.14 | +0.71% | 0.54x | MODERATE 49/100 | EXTREME 92/100 | Do nothing |
| 3 | NEAR/USD | 3.218 | 67.13 | -0.24% | 0.71x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.95224 | 61.51 | -0.11% | 0.94x | WEAK 36/100 | HIGH 68/100 | Watch |
| 5 | ASTER/USD | 0.48547 | 59.37 | -0.07% | 20.84x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 6 | XBT/USD | 60172.6 | 56.78 | -0.04% | 0.45x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ETH/USD | 1673.2 | 56.68 | -0.02% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | AUD/USD | 0.66296 | 55.09 | -0.05% | 2.74x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.124516 | 53.03 | -0.26% | 1.17x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 72.95 | 52.56 | -0.12% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.6746 | 49.86 | -0.18% | 0.08x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 568.42 | 48.75 | -0.09% | 0.47x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8419 | 90.78 | +0.70% | 1.19x | 14236 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD | 144.26 | 79.99 | +0.06% | 2.37x | 4999 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
