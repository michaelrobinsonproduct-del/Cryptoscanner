# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T23:01:25.147025+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51860457401
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d31ba5ffab3d7567abda18253cd6eab9887303e (atomic ledger/results publication)
**Ledger generation:** 5419 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.105362 | 91.689 | 80.340 | +9.93% | -0.73% | 3.31x | 5.2 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.08824 | 88.198 | 83.518 | +6.96% | +0.36% | 1.29x | 1.1 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 409.97 | 88.153 | 96.215 | +6.72% | -1.35% | 0.87x | 7.6 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | DGAI/USD | 0.70741 | 78.408 | 82.209 | +7.47% | -0.37% | 0.81x | 12.2 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0378 | 69.258 | 65.950 | +4.10% | +0.05% | 1.30x | 2.6 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1590.27 | 60.948 | 68.364 | +1.91% | -0.16% | 0.34x | 0.1 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.1302 | 60.875 | 66.045 | +9.80% | +0.31% | 0.33x | 29.3 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.81774 | 57.941 | 60.877 | +0.90% | -0.08% | 0.75x | 0.9 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XBT/USD | 49953.5 | 57.874 | 65.956 | +1.57% | +0.07% | 0.15x | 0.0 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 818 | 53.803 | 60.761 | +1.22% | -0.13% | 0.37x | 5.5 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 61.41 | 51.382 | 56.702 | +0.36% | -0.26% | 0.60x | 1.6 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5866 | 51.032 | 53.888 | +0.57% | -0.17% | 0.80x | 1.7 | 2026-12-25T23:01:19.026772+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.215 | 409.97 | -1.35% | 0.87x |
| 2 | CC/USD | 83.518 | 0.08824 | +0.36% | 1.29x |
| 3 | DGAI/USD | 82.209 | 0.70741 | -0.37% | 0.81x |
| 4 | CAP/USD | 80.340 | 0.105362 | -0.73% | 3.31x |
| 5 | ETH/USD | 68.364 | 1590.27 | -0.16% | 0.34x |
| 6 | USELESS/USD | 66.045 | 0.1302 | +0.31% | 0.33x |
| 7 | XBT/USD | 65.956 | 49953.5 | +0.07% | 0.15x |
| 8 | NIGHT/USD | 65.950 | 0.0378 | +0.05% | 1.30x |
| 9 | XRP/USD | 60.877 | 0.81774 | -0.08% | 0.75x |
| 10 | ZEC/USD | 60.761 | 818 | -0.13% | 0.37x |
| 11 | SOL/USD | 56.702 | 61.41 | -0.26% | 0.60x |
| 12 | SUI/USD | 53.888 | 0.5866 | -0.17% | 0.80x |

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

- Persisted scans: 5419; predictions: 52699; observations: 3272467.
- Matured sampled outcomes across 1/6/24/48h: 157407; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51860457401 · **Generation:** 5419 · **Legacy run:** 51860457401
**Main quote time:** 2026-12-25T23:01:25.147025+00:00 · **Legacy report time:** 2026-12-25T23:01:55.036984+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.105362 | 91.69 | -0.73% | 3.31x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.08824 | 88.20 | +0.36% | 1.29x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 409.97 | 88.15 | -1.35% | 0.87x | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | DGAI/USD | 0.70741 | 78.41 | -0.37% | 0.81x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.0378 | 69.26 | +0.05% | 1.30x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1590.27 | 60.95 | -0.16% | 0.34x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | USELESS/USD | 0.1302 | 60.87 | +0.31% | 0.33x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 8 | XRP/USD | 0.81774 | 57.94 | -0.08% | 0.75x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XBT/USD | 49953.5 | 57.87 | +0.07% | 0.15x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 818 | 53.80 | -0.13% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 61.41 | 51.38 | -0.26% | 0.60x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.5866 | 51.03 | -0.17% | 0.80x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08807 | 90.41 | +0.36% | 1.29x | 8737 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03785 | 86.23 | +0.05% | 1.30x | 15976 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
