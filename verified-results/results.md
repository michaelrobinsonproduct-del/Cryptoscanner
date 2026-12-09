# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T22:28:36.679505+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48419887960
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a34def1df9bd9d2560eb1a4dfe405843f2b0f109 (atomic ledger/results publication)
**Ledger generation:** 3597 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.41 | 94.447 | 98.423 | +6.89% | +0.54% | 0.33x | 3.2 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 50133.1 | 91.347 | 97.015 | +6.00% | +0.32% | 0.27x | 0.0 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.07859 | 90.394 | 80.629 | +11.71% | +1.53% | 1.21x | 16.6 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1504.81 | 86.097 | 92.422 | +5.35% | +0.29% | 0.22x | 0.1 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 24.173 | 76.942 | 81.603 | +5.11% | -0.08% | 0.58x | 0.4 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 61.99 | 75.017 | 81.288 | +3.87% | +0.31% | 0.22x | 1.6 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092748 | 71.975 | 74.624 | +11.23% | -0.05% | 0.76x | 18.2 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81386 | 69.194 | 77.013 | +3.21% | +0.07% | 0.18x | 1.0 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AAVE/USD | 91.4 | 65.924 | 70.776 | +3.27% | +0.25% | 0.39x | 3.3 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.44821 | 63.258 | 71.106 | +2.51% | +0.10% | 0.16x | 2.9 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5946 | 53.177 | 58.900 | +0.68% | +0.10% | 0.38x | 1.7 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0490352 | 52.533 | 61.796 | +1.05% | -0.07% | 0.11x | 1.1 | 2026-12-09T22:28:30.142070+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.423 | 63.41 | +0.54% | 0.33x |
| 2 | XBT/USD | 97.015 | 50133.1 | +0.32% | 0.27x |
| 3 | ETH/USD | 92.422 | 1504.81 | +0.29% | 0.22x |
| 4 | VVV/USD | 81.603 | 24.173 | -0.08% | 0.58x |
| 5 | SOL/USD | 81.288 | 61.99 | +0.31% | 0.22x |
| 6 | TRUST/USD | 80.629 | 0.07859 | +1.53% | 1.21x |
| 7 | XRP/USD | 77.013 | 0.81386 | +0.07% | 0.18x |
| 8 | CAP/USD | 74.624 | 0.092748 | -0.05% | 0.76x |
| 9 | LINK/USD | 71.106 | 7.44821 | +0.10% | 0.16x |
| 10 | AAVE/USD | 70.776 | 91.4 | +0.25% | 0.39x |
| 11 | XDG/USD | 61.796 | 0.0490352 | -0.07% | 0.11x |
| 12 | SUI/USD | 58.900 | 0.5946 | +0.10% | 0.38x |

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

- Persisted scans: 3597; predictions: 33892; observations: 2179572.
- Matured sampled outcomes across 1/6/24/48h: 95102; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48419887960 · **Generation:** 3597 · **Legacy run:** 48419887960
**Main quote time:** 2026-12-09T22:28:36.679505+00:00 · **Legacy report time:** 2026-12-09T22:29:01.967643+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.41 | 94.45 | +0.54% | 0.33x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD | 50133.1 | 91.35 | +0.32% | 0.27x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | TRUST/USD ⭐ | 0.07859 | 90.39 | +1.53% | 1.21x | STRONG 85/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1504.81 | 86.10 | +0.29% | 0.22x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 24.173 | 76.94 | -0.08% | 0.58x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 61.99 | 75.02 | +0.31% | 0.22x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.092748 | 71.98 | -0.05% | 0.76x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 8 | XRP/USD | 0.81386 | 69.19 | +0.07% | 0.18x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | AAVE/USD | 91.4 | 65.92 | +0.25% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.44821 | 63.26 | +0.10% | 0.16x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5946 | 53.18 | +0.10% | 0.38x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0490352 | 52.53 | -0.07% | 0.11x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07859 | 83.77 | +1.53% | 1.21x | 14904 | STRONG 82/100 | HIGH 68/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
