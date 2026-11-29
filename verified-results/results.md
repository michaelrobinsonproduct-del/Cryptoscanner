# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T06:48:31.815498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46234841737
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e656b092ae09f101e2dff41142574d573c3a41de (atomic ledger/results publication)
**Ledger generation:** 2266 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05582 | 94.389 | 95.213 | +6.00% | +0.76% | 0.54x | 3.6 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 722.03 | 64.564 | 57.449 | +0.39% | -0.51% | 1.97x | 0.6 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRX/USD | 0.300634 | 52.544 | 37.547 | +0.39% | -0.00% | 3.27x | 1.1 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.1 | 52.333 | 57.656 | +0.61% | -0.30% | 0.62x | 3.2 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SOL/USD | 70.87 | 48.966 | 58.168 | +0.55% | -0.10% | 0.13x | 1.4 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | LINK/USD | 9.23619 | 47.578 | 56.716 | +2.17% | -0.14% | 0.16x | 4.0 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | LIGHTER/USD | 2.633 | 32.906 | 44.246 | +3.13% | -1.09% | 0.41x | 19.0 | 2026-11-29T06:48:26.030733+00:00 | Not calibrated | WEAK 16/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.213 | 0.05582 | +0.76% | 0.54x |
| 2 | SOL/USD | 58.168 | 70.87 | -0.10% | 0.13x |
| 3 | HYPE/USD | 57.656 | 63.1 | -0.30% | 0.62x |
| 4 | ZEC/USD | 57.449 | 722.03 | -0.51% | 1.97x |
| 5 | LINK/USD | 56.716 | 9.23619 | -0.14% | 0.16x |
| 6 | LIGHTER/USD | 44.246 | 2.633 | -1.09% | 0.41x |
| 7 | TRX/USD | 37.547 | 0.300634 | -0.00% | 3.27x |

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

- Persisted scans: 2266; predictions: 19887; observations: 1372408.
- Matured sampled outcomes across 1/6/24/48h: 49701; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46234841737 · **Generation:** 2266 · **Legacy run:** 46234841737
**Main quote time:** 2026-11-29T06:48:31.815498+00:00 · **Legacy report time:** 2026-11-29T06:49:34.105353+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05582 | 94.39 | +0.76% | 0.54x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 722.03 | 64.56 | -0.51% | 1.97x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 3 | TRX/USD | 0.300634 | 52.54 | -0.00% | 3.27x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 4 | HYPE/USD | 63.1 | 52.33 | -0.30% | 0.62x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SOL/USD | 70.87 | 48.97 | -0.10% | 0.13x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | LINK/USD | 9.23619 | 47.58 | -0.14% | 0.16x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | LIGHTER/USD | 2.633 | 32.91 | -1.09% | 0.41x | WEAK 16/100 | EXTREME 91/100 | Do nothing |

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
