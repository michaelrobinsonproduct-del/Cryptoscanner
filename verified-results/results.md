# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T18:16:23.773657+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49145000350
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f14b7cc08fe388c9a16e77abb5f53bbea3b59274 (atomic ledger/results publication)
**Ledger generation:** 4029 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.62 | 95.387 | 80.476 | +3.93% | +0.21% | 2.39x | 3.2 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.437 | 90.850 | 72.820 | +5.25% | +0.61% | 5.46x | 8.6 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 727.69 | 80.104 | 66.714 | +1.92% | -0.32% | 3.66x | 3.4 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1477.37 | 72.223 | 64.504 | +1.36% | -0.02% | 1.78x | 0.1 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.79 | 66.414 | 62.718 | +1.23% | -0.05% | 1.40x | 1.7 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9707 | 65.367 | 72.537 | +4.86% | -0.05% | 0.31x | 4.5 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5166 | 64.914 | 65.295 | +1.75% | -0.06% | 0.99x | 4.0 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02427 | 64.744 | 72.877 | +8.93% | -0.41% | 0.39x | 16.5 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5535 | 64.073 | 50.867 | +2.86% | +0.00% | 2.32x | 1.8 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78771 | 60.304 | 64.421 | +1.35% | -0.07% | 0.62x | 0.1 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276147 | 58.741 | 43.755 | +1.25% | -0.00% | 3.12x | 0.3 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0479467 | 58.321 | 44.698 | +0.82% | -0.28% | 3.27x | 0.2 | 2026-12-13T18:16:14.600072+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 80.476 | 61.62 | +0.21% | 2.39x |
| 2 | KAS/USD | 72.877 | 0.02427 | -0.41% | 0.39x |
| 3 | VVV/USD | 72.820 | 23.437 | +0.61% | 5.46x |
| 4 | UNI/USD | 72.537 | 3.9707 | -0.05% | 0.31x |
| 5 | ZEC/USD | 66.714 | 727.69 | -0.32% | 3.66x |
| 6 | NEAR/USD | 65.295 | 2.5166 | -0.06% | 0.99x |
| 7 | ETH/USD | 64.504 | 1477.37 | -0.02% | 1.78x |
| 8 | XRP/USD | 64.421 | 0.78771 | -0.07% | 0.62x |
| 9 | SOL/USD | 62.718 | 57.79 | -0.05% | 1.40x |
| 10 | DOT/USD | 50.867 | 0.5535 | +0.00% | 2.32x |
| 11 | XDG/USD | 44.698 | 0.0479467 | -0.28% | 3.27x |
| 12 | TRX/USD | 43.755 | 0.276147 | -0.00% | 3.12x |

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

- Persisted scans: 4029; predictions: 38576; observations: 2437814.
- Matured sampled outcomes across 1/6/24/48h: 113467; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 964 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49145000350 · **Generation:** 4029 · **Legacy run:** 49145000350
**Main quote time:** 2026-12-13T18:16:23.773657+00:00 · **Legacy report time:** 2026-12-13T18:17:18.738571+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.62 | 95.39 | +0.21% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.437 | 90.85 | +0.61% | 5.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 727.69 | 80.10 | -0.32% | 3.66x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1477.37 | 72.22 | -0.02% | 1.78x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.79 | 66.41 | -0.05% | 1.40x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 3.9707 | 65.37 | -0.05% | 0.31x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.5166 | 64.91 | -0.06% | 0.99x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | KAS/USD | 0.02427 | 64.74 | -0.41% | 0.39x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 9 | DOT/USD | 0.5535 | 64.07 | +0.00% | 2.32x | STRONG 77/100 | HIGH 60/100 | Watch |
| 10 | XRP/USD | 0.78771 | 60.30 | -0.07% | 0.62x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | TRX/USD | 0.276147 | 58.74 | -0.00% | 3.12x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.0479467 | 58.32 | -0.28% | 3.27x | MODERATE 59/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.63 | 98.82 | +0.21% | 2.39x | 7567 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.437 | 86.46 | +0.61% | 5.46x | 5359 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
