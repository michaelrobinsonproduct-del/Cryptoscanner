# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:39:30.063381+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46401282038
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9016ec00508a968718ed6210a567970288a997fa (atomic ledger/results publication)
**Ledger generation:** 2433 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.0019 | 77.073 | 64.661 | +1.62% | -0.52% | 2.50x | 3.3 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.94016 | 71.650 | 56.746 | +0.26% | -0.02% | 2.92x | 0.1 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.3583 | 70.278 | 60.542 | +5.60% | -1.05% | 2.64x | 25.1 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ETH/USD | 1662.95 | 65.950 | 58.528 | +0.51% | +0.03% | 1.73x | 0.1 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04911 | 64.518 | 64.320 | +4.82% | +1.31% | 0.37x | 6.1 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0582505 | 63.743 | 64.902 | +1.42% | -0.20% | 0.98x | 0.0 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.12304 | 62.507 | 51.396 | +0.84% | +0.01% | 2.11x | 0.4 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 765.11 | 57.485 | 65.697 | +1.96% | +0.01% | 0.17x | 6.0 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 71.55 | 53.789 | 56.559 | +0.32% | -0.29% | 0.87x | 1.4 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.53e-06 | 50.141 | 52.445 | +1.70% | -0.45% | 1.00x | 5.7 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 66.19 | 48.117 | 56.782 | +0.47% | -0.56% | 0.41x | 3.0 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 3.67e-06 | 46.730 | 47.727 | +2.26% | +0.22% | 0.79x | 2.7 | 2026-11-30T10:39:24.193333+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 65.697 | 765.11 | +0.01% | 0.17x |
| 2 | XDG/USD | 64.902 | 0.0582505 | -0.20% | 0.98x |
| 3 | NEAR/USD | 64.661 | 3.0019 | -0.52% | 2.50x |
| 4 | SKY/USD | 64.320 | 0.04911 | +1.31% | 0.37x |
| 5 | ICNT/USD | 60.542 | 0.3583 | -1.05% | 2.64x |
| 6 | ETH/USD | 58.528 | 1662.95 | +0.03% | 1.73x |
| 7 | HYPE/USD | 56.782 | 66.19 | -0.56% | 0.41x |
| 8 | XRP/USD | 56.746 | 0.94016 | -0.02% | 2.92x |
| 9 | SOL/USD | 56.559 | 71.55 | -0.29% | 0.87x |
| 10 | PEPE/USD | 52.445 | 3.53e-06 | -0.45% | 1.00x |
| 11 | XLM/USD | 51.396 | 0.12304 | +0.01% | 2.11x |
| 12 | SHIB/USD | 47.727 | 3.67e-06 | +0.22% | 0.79x |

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

- Persisted scans: 2433; predictions: 21542; observations: 1474109.
- Matured sampled outcomes across 1/6/24/48h: 55583; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46401282038 · **Generation:** 2433 · **Legacy run:** 46401282038
**Main quote time:** 2026-11-30T10:39:30.063381+00:00 · **Legacy report time:** 2026-11-30T10:40:16.183085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.0019 | 77.07 | -0.52% | 2.50x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94016 | 71.65 | -0.02% | 2.92x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | ICNT/USD | 0.3583 | 70.28 | -1.05% | 2.64x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 4 | ETH/USD ⭐ | 1662.95 | 65.95 | +0.03% | 1.73x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | SKY/USD | 0.04911 | 64.52 | +1.31% | 0.37x | MODERATE 62/100 | VERY_HIGH 75/100 | Watch |
| 6 | XDG/USD | 0.0582505 | 63.74 | -0.20% | 0.98x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD | 0.12304 | 62.51 | +0.01% | 2.11x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 765.11 | 57.48 | +0.01% | 0.17x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 71.55 | 53.79 | -0.29% | 0.87x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | PEPE/USD | 3.53e-06 | 50.14 | -0.45% | 1.00x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | HYPE/USD | 66.19 | 48.12 | -0.56% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SHIB/USD | 3.67e-06 | 46.73 | +0.22% | 0.79x | MODERATE 53/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.94023 | 61.26 | +0.10% | 2.50x | 20395 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1662.81 | 58.97 | +0.18% | 1.13x | 42385 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
