# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T23:52:32.464610+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50412665246
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 102f55417a44ec6ca79f841f2e854e8f86ef8295 (atomic ledger/results publication)
**Ledger generation:** 4629 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.49 | 112.013 | 98.065 | +6.37% | -0.21% | 4.29x | 3.0 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3553 | 108.813 | 92.063 | +5.63% | +0.35% | 3.46x | 4.7 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002752 | 100.055 | 87.048 | +9.21% | -0.40% | 3.99x | 3.6 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.83845 | 98.888 | 90.029 | +5.22% | +0.01% | 1.88x | 3.1 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 123.2 | 95.498 | 79.970 | +6.78% | +0.11% | 3.34x | 4.1 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.941e-06 | 94.076 | 81.762 | +5.09% | +0.18% | 2.14x | 2.5 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1516.8 | 94.061 | 94.648 | +5.67% | -0.05% | 0.97x | 0.1 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 8 | VVV/USD | 28.132 | 93.581 | 97.870 | +7.84% | +0.04% | 0.55x | 4.3 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5903 | 87.262 | 94.672 | +5.79% | +0.22% | 0.15x | 1.7 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 4.3732 | 82.070 | 82.160 | +10.05% | -0.64% | 1.31x | 7.1 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 57.75 | 78.727 | 75.623 | +3.07% | -0.05% | 1.34x | 1.7 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0480301 | 74.843 | 81.355 | +5.27% | +0.23% | 0.24x | 0.2 | 2026-12-18T23:52:26.208208+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.065 | 66.49 | -0.21% | 4.29x |
| 2 | VVV/USD | 97.870 | 28.132 | +0.04% | 0.55x |
| 3 | SUI/USD | 94.672 | 0.5903 | +0.22% | 0.15x |
| 4 | ETH/USD | 94.648 | 1516.8 | -0.05% | 0.97x |
| 5 | NEAR/USD | 92.063 | 2.3553 | +0.35% | 3.46x |
| 6 | LINK/USD | 90.029 | 7.83845 | +0.01% | 1.88x |
| 7 | PUMP/USD | 87.048 | 0.002752 | -0.40% | 3.99x |
| 8 | UNI/USD | 82.160 | 4.3732 | -0.64% | 1.31x |
| 9 | PEPE/USD | 81.762 | 3.941e-06 | +0.18% | 2.14x |
| 10 | XDG/USD | 81.355 | 0.0480301 | +0.23% | 0.24x |
| 11 | QNT/USD | 79.970 | 123.2 | +0.11% | 3.34x |
| 12 | SOL/USD | 75.623 | 57.75 | -0.05% | 1.34x |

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

- Persisted scans: 4629; predictions: 45412; observations: 2797397.
- Matured sampled outcomes across 1/6/24/48h: 134950; gap abstentions: 42787. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50412665246 · **Generation:** 4629 · **Legacy run:** 50412665246
**Main quote time:** 2026-12-18T23:52:32.464610+00:00 · **Legacy report time:** 2026-12-18T23:53:07.114572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.49 | 112.01 | -0.21% | 4.29x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.3553 | 108.81 | +0.35% | 3.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.002752 | 100.06 | -0.40% | 3.99x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.83845 | 98.89 | +0.01% | 1.88x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD | 123.2 | 95.50 | +0.11% | 3.34x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.941e-06 | 94.08 | +0.18% | 2.14x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1516.8 | 94.06 | -0.05% | 0.97x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 8 | VVV/USD | 28.132 | 93.58 | +0.04% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5903 | 87.26 | +0.22% | 0.15x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 4.3732 | 82.07 | -0.64% | 1.31x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 57.75 | 78.73 | -0.05% | 1.34x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0480301 | 74.84 | +0.23% | 0.24x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3553 | 98.87 | +0.35% | 3.46x | 13618 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.971e-06 | 85.67 | +0.18% | 2.14x | 5844 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
