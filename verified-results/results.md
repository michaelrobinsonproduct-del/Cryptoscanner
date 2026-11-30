# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:19:22.610857+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46379993262
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d8273c8fd38a71570589fed34d5eeb623d9587b0 (atomic ledger/results publication)
**Ledger generation:** 2419 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0578483 | 74.680 | 59.395 | +0.72% | +0.06% | 2.82x | 0.0 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122331 | 62.648 | 48.711 | +0.26% | +0.22% | 2.28x | 0.4 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 71.57 | 55.433 | 56.755 | +0.35% | -0.04% | 0.89x | 1.4 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1659.47 | 53.802 | 57.056 | +0.30% | -0.12% | 0.73x | 0.1 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.94219 | 53.096 | 58.261 | +0.47% | -0.03% | 0.50x | 0.1 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 755.07 | 51.727 | 57.682 | +0.62% | -0.60% | 0.70x | 3.3 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 66.58 | 51.645 | 61.687 | +1.06% | -0.09% | 0.04x | 1.5 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.638 | 50.309 | 40.043 | +1.16% | +0.49% | 1.78x | 1.6 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9744 | 49.452 | 58.129 | +0.69% | -0.24% | 0.25x | 3.4 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.514e-06 | 49.117 | 50.591 | +1.24% | -0.09% | 0.90x | 5.7 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2422 | 48.926 | 33.720 | +0.37% | +0.04% | 10.64x | 4.1 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.005568 | 44.563 | 46.523 | +2.88% | -0.27% | 0.94x | 10.8 | 2026-11-30T08:19:15.181989+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 61.687 | 66.58 | -0.09% | 0.04x |
| 2 | XDG/USD | 59.395 | 0.0578483 | +0.06% | 2.82x |
| 3 | XRP/USD | 58.261 | 0.94219 | -0.03% | 0.50x |
| 4 | NEAR/USD | 58.129 | 2.9744 | -0.24% | 0.25x |
| 5 | ZEC/USD | 57.682 | 755.07 | -0.60% | 0.70x |
| 6 | ETH/USD | 57.056 | 1659.47 | -0.12% | 0.73x |
| 7 | SOL/USD | 56.755 | 71.57 | -0.04% | 0.89x |
| 8 | PEPE/USD | 50.591 | 3.514e-06 | -0.09% | 0.90x |
| 9 | XLM/USD | 48.711 | 0.122331 | +0.22% | 2.28x |
| 10 | SPACE/USD | 46.523 | 0.005568 | -0.27% | 0.94x |
| 11 | DOT/USD | 40.043 | 0.638 | +0.49% | 1.78x |
| 12 | WLD/USD | 33.720 | 0.2422 | +0.04% | 10.64x |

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

- Persisted scans: 2419; predictions: 21375; observations: 1465583.
- Matured sampled outcomes across 1/6/24/48h: 55130; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 184 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46379993262 · **Generation:** 2419 · **Legacy run:** 46379993262
**Main quote time:** 2026-11-30T08:19:22.610857+00:00 · **Legacy report time:** 2026-11-30T08:20:12.230381+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0578483 | 74.68 | +0.06% | 2.82x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD | 0.122331 | 62.65 | +0.22% | 2.28x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 71.57 | 55.43 | -0.04% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | ETH/USD | 1659.47 | 53.80 | -0.12% | 0.73x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | XRP/USD | 0.94219 | 53.10 | -0.03% | 0.50x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ZEC/USD | 755.07 | 51.73 | -0.60% | 0.70x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 66.58 | 51.64 | -0.09% | 0.04x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DOT/USD | 0.638 | 50.31 | +0.49% | 1.78x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | NEAR/USD | 2.9744 | 49.45 | -0.24% | 0.25x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.514e-06 | 49.12 | -0.09% | 0.90x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | WLD/USD | 0.2422 | 48.93 | +0.04% | 10.64x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | SPACE/USD | 0.005568 | 44.56 | -0.27% | 0.94x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |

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
