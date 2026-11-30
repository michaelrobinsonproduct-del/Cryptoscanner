# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:04:01.143931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46344223518
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0fe0195dc297f493cdd706cdc73bb7070804601d (atomic ledger/results publication)
**Ledger generation:** 2388 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 60400.7 | 75.355 | 60.207 | +0.75% | +0.03% | 3.80x | 0.0 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 768.84 | 75.306 | 69.774 | +2.45% | +0.10% | 1.51x | 4.8 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.548e-06 | 75.230 | 60.230 | +2.22% | +0.00% | 10.19x | 5.6 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 71.86 | 74.821 | 59.604 | +0.76% | +0.10% | 2.47x | 1.4 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94229 | 73.633 | 58.230 | +0.48% | +0.08% | 6.97x | 0.3 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1671.94 | 73.354 | 62.332 | +1.05% | +0.07% | 2.07x | 0.1 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.659 | 72.188 | 57.112 | +0.52% | +0.02% | 3.01x | 3.0 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 9.18102 | 61.918 | 51.906 | +0.37% | +0.33% | 1.84x | 3.5 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.439 | 61.462 | 45.606 | +0.83% | +0.17% | 6.07x | 3.1 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 186.2474 | 59.724 | 55.554 | +0.54% | -0.03% | 1.43x | 6.4 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.05504 | 59.026 | 68.727 | +6.13% | -0.51% | 0.28x | 10.9 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 66.2 | 57.730 | 56.889 | +0.49% | +0.35% | 0.91x | 3.0 | 2026-11-30T03:03:54.099693+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.774 | 768.84 | +0.10% | 1.51x |
| 2 | ZAMA/USD | 68.727 | 0.05504 | -0.51% | 0.28x |
| 3 | ETH/USD | 62.332 | 1671.94 | +0.07% | 2.07x |
| 4 | PEPE/USD | 60.230 | 3.548e-06 | +0.00% | 10.19x |
| 5 | XBT/USD | 60.207 | 60400.7 | +0.03% | 3.80x |
| 6 | SOL/USD | 59.604 | 71.86 | +0.10% | 2.47x |
| 7 | XRP/USD | 58.230 | 0.94229 | +0.08% | 6.97x |
| 8 | SUI/USD | 57.112 | 0.659 | +0.02% | 3.01x |
| 9 | HYPE/USD | 56.889 | 66.2 | +0.35% | 0.91x |
| 10 | TAO/USD | 55.554 | 186.2474 | -0.03% | 1.43x |
| 11 | LINK/USD | 51.906 | 9.18102 | +0.33% | 1.84x |
| 12 | AVAX/USD | 45.606 | 6.439 | +0.17% | 6.07x |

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

- Persisted scans: 2388; predictions: 21005; observations: 1446706.
- Matured sampled outcomes across 1/6/24/48h: 53933; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46344223518 · **Generation:** 2388 · **Legacy run:** 46344223518
**Main quote time:** 2026-11-30T03:04:01.143931+00:00 · **Legacy report time:** 2026-11-30T03:04:51.889949+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 60400.7 | 75.35 | +0.03% | 3.80x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 768.84 | 75.31 | +0.10% | 1.51x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.548e-06 | 75.23 | +0.00% | 10.19x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 71.86 | 74.82 | +0.10% | 2.47x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.94229 | 73.63 | +0.08% | 6.97x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1671.94 | 73.35 | +0.07% | 2.07x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.659 | 72.19 | +0.02% | 3.01x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 9.18102 | 61.92 | +0.33% | 1.84x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | AVAX/USD | 6.439 | 61.46 | +0.17% | 6.07x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 186.2474 | 59.72 | -0.03% | 1.43x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | ZAMA/USD | 0.05504 | 59.03 | -0.51% | 0.28x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 12 | HYPE/USD | 66.2 | 57.73 | +0.35% | 0.91x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 769.52 | 77.31 | +0.10% | 1.51x | 25805 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1672.8 | 69.60 | +0.07% | 2.07x | 41263 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.94289 | 65.55 | +0.08% | 6.97x | 21405 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 71.9 | 65.16 | +0.10% | 2.47x | 38497 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, SOL/USD, XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
