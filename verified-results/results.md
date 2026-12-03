# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:18:04.785369+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47113646293
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** ff1da0f429efe4bc89c7b65d077424d5d56cc6b9 (atomic ledger/results publication)
**Ledger generation:** 2864 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2434 | 110.138 | 70.138 | +3.24% | +5.50% | 2.89x | 15.1 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | INJ/USD | 6.149 | 82.210 | 51.822 | +2.08% | +3.08% | 2.51x | 13.0 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | PAXG/USD | 3751.11 | 74.964 | 76.723 | +3.35% | +0.48% | 0.58x | 3.5 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CT/USD | 0.1445 | 73.570 | 62.739 | +7.43% | +2.55% | 0.81x | 27.7 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | BAT/USD | 0.07271 | 61.273 | 47.077 | +2.65% | +3.01% | 0.92x | 6.9 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | XAUT/USD | 3747.6 | 58.948 | 59.506 | +3.18% | +0.50% | 0.70x | 0.3 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7815 | 56.453 | 40.927 | +0.76% | +3.24% | 0.93x | 6.4 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XPL/USD | 0.0461 | 43.496 | 38.430 | +1.43% | +0.91% | 1.05x | 8.7 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SHX/USD | 0.003305 | 21.049 | 33.540 | +3.28% | -1.05% | 0.28x | 42.4 | 2026-12-03T13:18:01.374616+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 76.723 | 3751.11 | +0.48% | 0.58x |
| 2 | NEAR/USD | 70.138 | 3.2434 | +5.50% | 2.89x |
| 3 | CT/USD | 62.739 | 0.1445 | +2.55% | 0.81x |
| 4 | XAUT/USD | 59.506 | 3747.6 | +0.50% | 0.70x |
| 5 | INJ/USD | 51.822 | 6.149 | +3.08% | 2.51x |
| 6 | BAT/USD | 47.077 | 0.07271 | +3.01% | 0.92x |
| 7 | TRUMP/USD | 40.927 | 0.7815 | +3.24% | 0.93x |
| 8 | XPL/USD | 38.430 | 0.0461 | +0.91% | 1.05x |
| 9 | SHX/USD | 33.540 | 0.003305 | -1.05% | 0.28x |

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

- Persisted scans: 2864; predictions: 26079; observations: 1737127.
- Matured sampled outcomes across 1/6/24/48h: 72723; gap abstentions: 27243. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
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

**Writer:** 47113646293 · **Generation:** 2864 · **Legacy run:** 47113646293
**Main quote time:** 2026-12-03T13:18:04.785369+00:00 · **Legacy report time:** 2026-12-03T13:18:46.109383+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2434 | 110.14 | +5.50% | 2.89x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | INJ/USD ⭐ | 6.149 | 82.21 | +3.08% | 2.51x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 3 | PAXG/USD | 3751.11 | 74.96 | +0.48% | 0.58x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | CT/USD | 0.1445 | 73.57 | +2.55% | 0.81x | MODERATE 57/100 | EXTREME 86/100 | Do nothing |
| 5 | BAT/USD | 0.07271 | 61.27 | +3.01% | 0.92x | MODERATE 61/100 | VERY_HIGH 77/100 | Watch |
| 6 | XAUT/USD | 3747.6 | 58.95 | +0.50% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRUMP/USD | 0.7815 | 56.45 | +3.24% | 0.93x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 8 | XPL/USD ⭐ | 0.0461 | 43.50 | +0.91% | 1.05x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 9 | SHX/USD | 0.003305 | 21.05 | -1.05% | 0.28x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.227 | 85.22 | +5.50% | 2.89x | 39308 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | INJ/USD ⭐ | 6.149 | 69.25 | +3.08% | 2.51x | 9495 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 3 | XPL/USD ⭐ | 0.0461 | 50.08 | +0.91% | 1.05x | 4048 | STRONG 70/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NEAR/USD, INJ/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
