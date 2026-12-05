# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T14:58:05.409431+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47532689766
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bc21f57d77cc7660db1093a3b054efd6cd66b134 (atomic ledger/results publication)
**Ledger generation:** 3136 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11324 | 101.723 | 91.163 | +7.57% | +2.15% | 0.98x | 17.7 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.07265 | 71.184 | 65.348 | +6.15% | -1.83% | 3.04x | 35.9 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | ASTER/USD | 0.37136 | 68.378 | 78.675 | +9.08% | -1.17% | 0.56x | 13.5 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | VVV/USD | 22.718 | 67.197 | 85.301 | +5.08% | -2.12% | 0.25x | 10.6 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | CT/USD | 0.134 | 64.242 | 65.503 | +7.98% | +0.00% | 0.87x | 22.4 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | TON/USD | 0.723 | 61.034 | 70.537 | +5.24% | -1.50% | 0.80x | 13.9 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.65807 | 58.578 | 55.019 | +0.28% | -0.02% | 1.37x | 4.0 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.10574 | 58.176 | 65.406 | +1.93% | -0.51% | 0.53x | 6.2 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 2.821e-06 | 53.241 | 59.753 | +1.44% | -0.70% | 0.70x | 10.6 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04453 | 52.840 | 60.863 | +1.16% | -0.45% | 0.42x | 4.5 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.82005 | 43.667 | 44.841 | +2.06% | -0.16% | 0.96x | 26.9 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | SKY/USD | 0.0413 | 42.649 | 51.195 | +3.25% | -0.53% | 0.41x | 14.5 | 2026-12-05T14:57:57.180345+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.163 | 0.11324 | +2.15% | 0.98x |
| 2 | VVV/USD | 85.301 | 22.718 | -2.12% | 0.25x |
| 3 | ASTER/USD | 78.675 | 0.37136 | -1.17% | 0.56x |
| 4 | TON/USD | 70.537 | 0.723 | -1.50% | 0.80x |
| 5 | CT/USD | 65.503 | 0.134 | +0.00% | 0.87x |
| 6 | XLM/USD | 65.406 | 0.10574 | -0.51% | 0.53x |
| 7 | USELESS/USD | 65.348 | 0.07265 | -1.83% | 3.04x |
| 8 | HBAR/USD | 60.863 | 0.04453 | -0.45% | 0.42x |
| 9 | PEPE/USD | 59.753 | 2.821e-06 | -0.70% | 0.70x |
| 10 | AUD/USD | 55.019 | 0.65807 | -0.02% | 1.37x |
| 11 | SKY/USD | 51.195 | 0.0413 | -0.53% | 0.41x |
| 12 | DGAI/USD | 44.841 | 0.82005 | -0.16% | 0.96x |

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

- Persisted scans: 3136; predictions: 28603; observations: 1901898.
- Matured sampled outcomes across 1/6/24/48h: 79193; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47532689766 · **Generation:** 3136 · **Legacy run:** 47532689766
**Main quote time:** 2026-12-05T14:58:05.409431+00:00 · **Legacy report time:** 2026-12-05T14:58:39.976280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11324 | 101.72 | +2.15% | 0.98x | STRONG 75/100 | HIGH 68/100 | Watch |
| 2 | USELESS/USD | 0.07265 | 71.18 | -1.83% | 3.04x | MODERATE 51/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | ASTER/USD | 0.37136 | 68.38 | -1.17% | 0.56x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 4 | VVV/USD | 22.718 | 67.20 | -2.12% | 0.25x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 5 | CT/USD | 0.134 | 64.24 | +0.00% | 0.87x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 6 | TON/USD | 0.723 | 61.03 | -1.50% | 0.80x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | AUD/USD | 0.65807 | 58.58 | -0.02% | 1.37x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.10574 | 58.18 | -0.51% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEPE/USD | 2.821e-06 | 53.24 | -0.70% | 0.70x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | HBAR/USD | 0.04453 | 52.84 | -0.45% | 0.42x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DGAI/USD | 0.82005 | 43.67 | -0.16% | 0.96x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | SKY/USD | 0.0413 | 42.65 | -0.53% | 0.41x | WEAK 21/100 | EXTREME 87/100 | Do nothing |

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
