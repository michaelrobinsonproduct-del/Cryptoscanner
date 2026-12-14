# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T05:46:19.778011+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49221065773
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dac8b95698d83306c5dd4c9dc6cc88577bdbbf21 (atomic ledger/results publication)
**Ledger generation:** 4075 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00722 | 73.484 | 73.485 | +6.80% | +1.54% | 0.23x | 13.9 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5173 | 70.291 | 55.944 | +0.45% | -0.13% | 4.29x | 4.4 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1473.9 | 53.951 | 56.522 | +0.32% | -0.01% | 0.75x | 1.5 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SOL/USD | 57.71 | 52.535 | 57.546 | +0.49% | -0.26% | 0.63x | 1.7 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03858 | 51.290 | 48.831 | +1.42% | +0.26% | 1.12x | 2.6 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09501 | 45.148 | 53.499 | +2.22% | -0.57% | 0.45x | 9.5 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HBAR/USD | 0.04813 | 37.575 | 44.096 | +1.95% | -0.02% | 0.36x | 4.2 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.12359 | 36.200 | 40.400 | +0.28% | -0.20% | 0.68x | 4.4 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.5792 | 35.527 | 39.156 | +0.35% | -0.07% | 0.67x | 1.7 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.76 | 35.301 | 33.018 | +0.26% | +0.05% | 1.20x | 3.5 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0480804 | 32.810 | 40.428 | +0.45% | -0.13% | 0.30x | 0.5 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.25855 | 29.557 | 40.236 | +0.71% | -0.18% | 0.02x | 2.7 | 2026-12-14T05:46:13.672854+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.485 | 0.00722 | +1.54% | 0.23x |
| 2 | SOL/USD | 57.546 | 57.71 | -0.26% | 0.63x |
| 3 | ETH/USD | 56.522 | 1473.9 | -0.01% | 0.75x |
| 4 | NEAR/USD | 55.944 | 2.5173 | -0.13% | 4.29x |
| 5 | ALGO/USD | 53.499 | 0.09501 | -0.57% | 0.45x |
| 6 | NIGHT/USD | 48.831 | 0.03858 | +0.26% | 1.12x |
| 7 | HBAR/USD | 44.096 | 0.04813 | -0.02% | 0.36x |
| 8 | XDG/USD | 40.428 | 0.0480804 | -0.13% | 0.30x |
| 9 | XLM/USD | 40.400 | 0.12359 | -0.20% | 0.68x |
| 10 | LINK/USD | 40.236 | 7.25855 | -0.18% | 0.02x |
| 11 | SUI/USD | 39.156 | 0.5792 | -0.07% | 0.67x |
| 12 | AVAX/USD | 33.018 | 5.76 | +0.05% | 1.20x |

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

- Persisted scans: 4075; predictions: 39098; observations: 2465506.
- Matured sampled outcomes across 1/6/24/48h: 115790; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49221065773 · **Generation:** 4075 · **Legacy run:** 49221065773
**Main quote time:** 2026-12-14T05:46:19.778011+00:00 · **Legacy report time:** 2026-12-14T05:47:14.652892+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00722 | 73.48 | +1.54% | 0.23x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 2 | NEAR/USD | 2.5173 | 70.29 | -0.13% | 4.29x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1473.9 | 53.95 | -0.01% | 0.75x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SOL/USD | 57.71 | 52.54 | -0.26% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | NIGHT/USD | 0.03858 | 51.29 | +0.26% | 1.12x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.09501 | 45.15 | -0.57% | 0.45x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HBAR/USD | 0.04813 | 37.58 | -0.02% | 0.36x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | XLM/USD | 0.12359 | 36.20 | -0.20% | 0.68x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SUI/USD | 0.5792 | 35.53 | -0.07% | 0.67x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AVAX/USD | 5.76 | 35.30 | +0.05% | 1.20x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | XDG/USD | 0.0480804 | 32.81 | -0.13% | 0.30x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.25855 | 29.56 | -0.18% | 0.02x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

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
