# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T07:56:07.535075+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50251323709
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b473454777d4d1b740bb1386cd393f156606c44f (atomic ledger/results publication)
**Ledger generation:** 4570 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0086 | 91.497 | 90.468 | +7.90% | +0.82% | 0.69x | 11.6 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LINK/USD | 7.62782 | 67.663 | 69.144 | +2.40% | +0.03% | 0.83x | 5.3 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.1 | 65.659 | 60.022 | +0.94% | -0.66% | 1.89x | 3.2 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2642 | 60.359 | 63.812 | +1.54% | -0.08% | 0.70x | 4.0 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5634 | 59.683 | 60.886 | +0.97% | -0.42% | 1.09x | 1.8 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRX/USD | 0.280266 | 59.669 | 44.644 | +0.74% | +0.01% | 2.73x | 2.0 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10431 | 59.188 | 65.152 | +2.20% | +0.35% | 0.23x | 10.6 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AUD/USD | 0.6467 | 56.722 | 41.613 | +0.33% | +0.02% | 2.60x | 0.9 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0459201 | 56.414 | 57.181 | +0.65% | -0.10% | 0.97x | 0.3 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XMR/USD | 363.1 | 55.483 | 57.636 | +1.50% | +0.05% | 0.76x | 15.7 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CC/USD | 0.07399 | 41.220 | 46.420 | +1.09% | -0.20% | 0.58x | 1.4 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5776 | 36.813 | 46.150 | +1.40% | -0.19% | 0.16x | 1.7 | 2026-12-18T07:55:59.844848+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.468 | 0.0086 | +0.82% | 0.69x |
| 2 | LINK/USD | 69.144 | 7.62782 | +0.03% | 0.83x |
| 3 | ALGO/USD | 65.152 | 0.10431 | +0.35% | 0.23x |
| 4 | NEAR/USD | 63.812 | 2.2642 | -0.08% | 0.70x |
| 5 | SUI/USD | 60.886 | 0.5634 | -0.42% | 1.09x |
| 6 | HYPE/USD | 60.022 | 63.1 | -0.66% | 1.89x |
| 7 | XMR/USD | 57.636 | 363.1 | +0.05% | 0.76x |
| 8 | XDG/USD | 57.181 | 0.0459201 | -0.10% | 0.97x |
| 9 | CC/USD | 46.420 | 0.07399 | -0.20% | 0.58x |
| 10 | DOT/USD | 46.150 | 0.5776 | -0.19% | 0.16x |
| 11 | TRX/USD | 44.644 | 0.280266 | +0.01% | 2.73x |
| 12 | AUD/USD | 41.613 | 0.6467 | +0.02% | 2.60x |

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

- Persisted scans: 4570; predictions: 44709; observations: 2761929.
- Matured sampled outcomes across 1/6/24/48h: 133556; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50251323709 · **Generation:** 4570 · **Legacy run:** 50251323709
**Main quote time:** 2026-12-18T07:56:07.535075+00:00 · **Legacy report time:** 2026-12-18T07:56:34.553335+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0086 | 91.50 | +0.82% | 0.69x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 2 | LINK/USD | 7.62782 | 67.66 | +0.03% | 0.83x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 63.1 | 65.66 | -0.66% | 1.89x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.2642 | 60.36 | -0.08% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | SUI/USD | 0.5634 | 59.68 | -0.42% | 1.09x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | TRX/USD | 0.280266 | 59.67 | +0.01% | 2.73x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | ALGO/USD | 0.10431 | 59.19 | +0.35% | 0.23x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 8 | AUD/USD | 0.6467 | 56.72 | +0.02% | 2.60x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0459201 | 56.41 | -0.10% | 0.97x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | XMR/USD | 363.1 | 55.48 | +0.05% | 0.76x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | CC/USD | 0.07399 | 41.22 | -0.20% | 0.58x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DOT/USD | 0.5776 | 36.81 | -0.19% | 0.16x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04187 | 67.36 | +0.07% | 11.63x | 4337 | STRONG 74/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
