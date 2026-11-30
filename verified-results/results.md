# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T05:19:53.070629+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46358256008
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 051380f4ec8d59369af8db186d2cab2a952bc882 (atomic ledger/results publication)
**Ledger generation:** 2402 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.018 | 81.945 | 58.092 | +1.49% | +1.77% | 3.19x | 6.6 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1678.45 | 80.587 | 65.086 | +1.45% | +0.10% | 3.11x | 0.1 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 415.02 | 78.117 | 67.378 | +1.79% | +1.34% | 1.40x | 0.2 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 60265.4 | 74.073 | 58.627 | +0.52% | +0.09% | 9.01x | 0.0 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 767.37 | 66.712 | 69.442 | +2.26% | +0.18% | 0.64x | 2.7 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 71.88 | 64.922 | 59.801 | +0.79% | +0.07% | 1.48x | 1.4 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 67.24 | 64.592 | 67.963 | +2.06% | +0.06% | 0.63x | 3.0 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94328 | 60.271 | 58.439 | +0.59% | +0.05% | 1.16x | 1.4 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AKT/USD | 0.487 | 58.293 | 51.710 | +3.13% | +0.66% | 1.33x | 4.1 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0575855 | 57.064 | 55.000 | +0.26% | +0.03% | 1.19x | 1.3 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.985 | 56.872 | 60.982 | +1.05% | +0.18% | 0.50x | 2.7 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 6.433 | 54.095 | 45.039 | +0.74% | +0.11% | 1.85x | 3.1 | 2026-11-30T05:19:44.572950+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.442 | 767.37 | +0.18% | 0.64x |
| 2 | HYPE/USD | 67.963 | 67.24 | +0.06% | 0.63x |
| 3 | XMR/USD | 67.378 | 415.02 | +1.34% | 1.40x |
| 4 | ETH/USD | 65.086 | 1678.45 | +0.10% | 3.11x |
| 5 | NEAR/USD | 60.982 | 2.985 | +0.18% | 0.50x |
| 6 | SOL/USD | 59.801 | 71.88 | +0.07% | 1.48x |
| 7 | XBT/USD | 58.627 | 60265.4 | +0.09% | 9.01x |
| 8 | XRP/USD | 58.439 | 0.94328 | +0.05% | 1.16x |
| 9 | VVV/USD | 58.092 | 26.018 | +1.77% | 3.19x |
| 10 | XDG/USD | 55.000 | 0.0575855 | +0.03% | 1.19x |
| 11 | AKT/USD | 51.710 | 0.487 | +0.66% | 1.33x |
| 12 | AVAX/USD | 45.039 | 6.433 | +0.11% | 1.85x |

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

- Persisted scans: 2402; predictions: 21173; observations: 1455232.
- Matured sampled outcomes across 1/6/24/48h: 54517; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46358256008 · **Generation:** 2402 · **Legacy run:** 46358256008
**Main quote time:** 2026-11-30T05:19:53.070629+00:00 · **Legacy report time:** 2026-11-30T05:20:45.655743+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.018 | 81.95 | +1.77% | 3.19x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1678.45 | 80.59 | +0.10% | 3.11x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 415.02 | 78.12 | +1.34% | 1.40x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 60265.4 | 74.07 | +0.09% | 9.01x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 767.37 | 66.71 | +0.18% | 0.64x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 71.88 | 64.92 | +0.07% | 1.48x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 67.24 | 64.59 | +0.06% | 0.63x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.94328 | 60.27 | +0.05% | 1.16x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | AKT/USD ⭐ | 0.487 | 58.29 | +0.66% | 1.33x | STRONG 84/100 | HIGH 60/100 | Watch |
| 10 | XDG/USD | 0.0575855 | 57.06 | +0.03% | 1.19x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 11 | NEAR/USD | 2.985 | 56.87 | +0.18% | 0.50x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 6.433 | 54.09 | +0.11% | 1.85x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.005616 | 81.98 | +1.92% | 12.57x | 3652 | STRONG 81/100 | EXTREME 89/100 | Do nothing |
| 2 | AKT/USD ⭐ | 0.487 | 74.12 | +0.33% | 2.38x | 2159 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** AKT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
