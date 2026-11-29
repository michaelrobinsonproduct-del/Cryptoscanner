# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:39:30.666376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46307277920
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4674b030e2fbebc8c9a0468e4025923a3475d358 (atomic ledger/results publication)
**Ledger generation:** 2350 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.05 | 94.240 | 80.236 | +3.71% | -0.20% | 2.54x | 1.5 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZRO/USD | 1.143 | 92.447 | 72.606 | +7.83% | +0.97% | 4.83x | 17.5 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.05462 | 89.293 | 76.474 | +3.72% | -0.44% | 3.78x | 9.2 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0577881 | 77.941 | 63.315 | +1.91% | -0.07% | 3.26x | 0.5 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 745.76 | 77.608 | 79.211 | +3.69% | -0.42% | 1.05x | 3.2 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1179 | 75.313 | 71.856 | +10.81% | +1.81% | 0.44x | 8.5 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.5e-06 | 72.215 | 67.729 | +3.67% | -0.06% | 1.48x | 5.7 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002669 | 71.901 | 69.474 | +5.12% | -0.30% | 1.39x | 3.7 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 71.89 | 70.783 | 68.309 | +2.00% | -0.11% | 1.30x | 1.4 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94276 | 69.343 | 57.563 | +0.37% | +0.01% | 2.18x | 0.1 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 185.9604 | 67.092 | 67.806 | +2.29% | +0.04% | 0.91x | 4.2 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 60206.6 | 63.991 | 65.416 | +1.49% | +0.04% | 0.84x | 0.0 | 2026-11-29T20:39:22.912848+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 80.236 | 65.05 | -0.20% | 2.54x |
| 2 | ZEC/USD | 79.211 | 745.76 | -0.42% | 1.05x |
| 3 | NIGHT/USD | 76.474 | 0.05462 | -0.44% | 3.78x |
| 4 | ZRO/USD | 72.606 | 1.143 | +0.97% | 4.83x |
| 5 | PONS/USD | 71.856 | 0.1179 | +1.81% | 0.44x |
| 6 | PUMP/USD | 69.474 | 0.002669 | -0.30% | 1.39x |
| 7 | SOL/USD | 68.309 | 71.89 | -0.11% | 1.30x |
| 8 | TAO/USD | 67.806 | 185.9604 | +0.04% | 0.91x |
| 9 | PEPE/USD | 67.729 | 3.5e-06 | -0.06% | 1.48x |
| 10 | XBT/USD | 65.416 | 60206.6 | +0.04% | 0.84x |
| 11 | XDG/USD | 63.315 | 0.0577881 | -0.07% | 3.26x |
| 12 | XRP/USD | 57.563 | 0.94276 | +0.01% | 2.18x |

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

- Persisted scans: 2350; predictions: 20613; observations: 1423564.
- Matured sampled outcomes across 1/6/24/48h: 52368; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46307277920 · **Generation:** 2350 · **Legacy run:** 46307277920
**Main quote time:** 2026-11-29T20:39:30.666376+00:00 · **Legacy report time:** 2026-11-29T20:40:32.989065+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.05 | 94.24 | -0.20% | 2.54x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | ZRO/USD | 1.143 | 92.45 | +0.97% | 4.83x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | NIGHT/USD | 0.05462 | 89.29 | -0.44% | 3.78x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0577881 | 77.94 | -0.07% | 3.26x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 745.76 | 77.61 | -0.42% | 1.05x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | PONS/USD | 0.1179 | 75.31 | +1.81% | 0.44x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.5e-06 | 72.21 | -0.06% | 1.48x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | PUMP/USD | 0.002669 | 71.90 | -0.30% | 1.39x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 71.89 | 70.78 | -0.11% | 1.30x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.94276 | 69.34 | +0.01% | 2.18x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 185.9604 | 67.09 | +0.04% | 0.91x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 60206.6 | 63.99 | +0.04% | 0.84x | MODERATE 52/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.499e-06 | 87.96 | +0.09% | 1.95x | 6789 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | JUP/USD | 0.24929 | 87.65 | +0.57% | 7.13x | 2644 | STRONG 99/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
