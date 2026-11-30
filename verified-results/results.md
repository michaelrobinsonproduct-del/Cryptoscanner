# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:11:19.621062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46524200278
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bac3364faaa47ea3d47ce2233e1b14d3f00b5908 (atomic ledger/results publication)
**Ledger generation:** 2500 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 807.69 | 117.488 | 95.353 | +7.63% | +2.57% | 1.93x | 9.3 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0584587 | 83.557 | 64.906 | +1.78% | +0.73% | 4.12x | 1.2 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 3.0167 | 79.881 | 67.347 | +2.12% | +1.23% | 1.64x | 5.0 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 66.16 | 76.567 | 56.463 | +0.42% | +1.02% | 3.69x | 3.0 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PEPE/USD | 3.537e-06 | 74.989 | 52.967 | +1.90% | +1.40% | 2.80x | 2.8 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.6604 | 74.480 | 59.368 | +0.73% | +0.96% | 2.03x | 1.5 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PUMP/USD | 0.002714 | 70.107 | 50.463 | +1.95% | +1.27% | 2.33x | 3.7 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XLM/USD | 0.123224 | 67.826 | 56.935 | +0.99% | +0.69% | 1.74x | 3.4 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | QNT/USD | 140.95 | 67.117 | 62.500 | +3.61% | +1.09% | 0.92x | 7.1 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | RE/USD | 0.22093 | 63.330 | 69.214 | +11.33% | +0.55% | 0.14x | 20.4 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.145386 | 61.595 | 51.521 | +0.87% | +0.65% | 1.68x | 3.0 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 12 | USELESS/USD | 0.08084 | 60.406 | 63.290 | +11.87% | -0.47% | 0.95x | 34.7 | 2026-11-30T22:11:10.808406+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.353 | 807.69 | +2.57% | 1.93x |
| 2 | RE/USD | 69.214 | 0.22093 | +0.55% | 0.14x |
| 3 | NEAR/USD | 67.347 | 3.0167 | +1.23% | 1.64x |
| 4 | XDG/USD | 64.906 | 0.0584587 | +0.73% | 4.12x |
| 5 | USELESS/USD | 63.290 | 0.08084 | -0.47% | 0.95x |
| 6 | QNT/USD | 62.500 | 140.95 | +1.09% | 0.92x |
| 7 | SUI/USD | 59.368 | 0.6604 | +0.96% | 2.03x |
| 8 | XLM/USD | 56.935 | 0.123224 | +0.69% | 1.74x |
| 9 | HYPE/USD | 56.463 | 66.16 | +1.02% | 3.69x |
| 10 | PEPE/USD | 52.967 | 3.537e-06 | +1.40% | 2.80x |
| 11 | ADA/USD | 51.521 | 0.145386 | +0.65% | 1.68x |
| 12 | PUMP/USD | 50.463 | 0.002714 | +1.27% | 2.33x |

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

- Persisted scans: 2500; predictions: 22296; observations: 1514948.
- Matured sampled outcomes across 1/6/24/48h: 58231; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46524200278 · **Generation:** 2500 · **Legacy run:** 46524200278
**Main quote time:** 2026-11-30T22:11:19.621062+00:00 · **Legacy report time:** 2026-11-30T22:12:14.067689+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 807.69 | 117.49 | +2.57% | 1.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0584587 | 83.56 | +0.73% | 4.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.0167 | 79.88 | +1.23% | 1.64x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 66.16 | 76.57 | +1.02% | 3.69x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.537e-06 | 74.99 | +1.40% | 2.80x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD | 0.6604 | 74.48 | +0.96% | 2.03x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | PUMP/USD | 0.002714 | 70.11 | +1.27% | 2.33x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | XLM/USD | 0.123224 | 67.83 | +0.69% | 1.74x | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | QNT/USD | 140.95 | 67.12 | +1.09% | 0.92x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | RE/USD | 0.22093 | 63.33 | +0.55% | 0.14x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 11 | ADA/USD | 0.145386 | 61.59 | +0.65% | 1.68x | STRONG 76/100 | HIGH 55/100 | Watch |
| 12 | USELESS/USD | 0.08084 | 60.41 | -0.47% | 0.95x | WEAK 25/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 809.69 | 96.43 | +2.57% | 1.93x | 26013 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0584831 | 79.51 | +0.73% | 4.12x | 6878 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD | 94.7 | 76.24 | +1.12% | 1.95x | 3463 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 3.0147 | 76.23 | +1.23% | 1.64x | 12037 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, XDG/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
