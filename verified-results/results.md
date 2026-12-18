# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T08:12:43.212259+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50253442652
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76b86078a58294073c5bb037a331ffcb7c7d34d9 (atomic ledger/results publication)
**Ledger generation:** 4571 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 363.91 | 82.479 | 66.936 | +1.72% | +0.67% | 2.22x | 0.3 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0085 | 81.579 | 84.177 | +6.65% | -0.12% | 0.80x | 23.6 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10434 | 76.085 | 66.805 | +2.23% | -0.29% | 2.07x | 7.7 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.57112 | 73.425 | 66.446 | +1.64% | -0.49% | 1.95x | 0.0 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5621 | 73.186 | 58.363 | +0.73% | -0.04% | 3.88x | 3.6 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.01 | 70.234 | 59.806 | +0.80% | -0.08% | 2.08x | 1.6 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.257 | 61.731 | 61.322 | +1.22% | -0.40% | 1.24x | 4.4 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.280443 | 61.696 | 46.257 | +0.80% | +0.09% | 5.18x | 0.0 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2244 | 60.955 | 51.737 | +1.40% | +0.40% | 1.72x | 4.5 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0459023 | 53.040 | 56.450 | +0.61% | -0.04% | 0.68x | 0.6 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5761 | 48.612 | 44.313 | +1.14% | -0.14% | 1.50x | 1.7 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64715 | 45.587 | 42.050 | +0.40% | +0.05% | 1.33x | 1.2 | 2026-12-18T08:12:34.409694+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.177 | 0.0085 | -0.12% | 0.80x |
| 2 | XMR/USD | 66.936 | 363.91 | +0.67% | 2.22x |
| 3 | ALGO/USD | 66.805 | 0.10434 | -0.29% | 2.07x |
| 4 | LINK/USD | 66.446 | 7.57112 | -0.49% | 1.95x |
| 5 | NEAR/USD | 61.322 | 2.257 | -0.40% | 1.24x |
| 6 | HYPE/USD | 59.806 | 63.01 | -0.08% | 2.08x |
| 7 | SUI/USD | 58.363 | 0.5621 | -0.04% | 3.88x |
| 8 | XDG/USD | 56.450 | 0.0459023 | -0.04% | 0.68x |
| 9 | WLD/USD | 51.737 | 0.2244 | +0.40% | 1.72x |
| 10 | TRX/USD | 46.257 | 0.280443 | +0.09% | 5.18x |
| 11 | DOT/USD | 44.313 | 0.5761 | -0.14% | 1.50x |
| 12 | AUD/USD | 42.050 | 0.64715 | +0.05% | 1.33x |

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

- Persisted scans: 4571; predictions: 44721; observations: 2762528.
- Matured sampled outcomes across 1/6/24/48h: 133604; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50253442652 · **Generation:** 4571 · **Legacy run:** 50253442652
**Main quote time:** 2026-12-18T08:12:43.212259+00:00 · **Legacy report time:** 2026-12-18T08:13:20.799107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 363.91 | 82.48 | +0.67% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.0085 | 81.58 | -0.12% | 0.80x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 3 | ALGO/USD | 0.10434 | 76.08 | -0.29% | 2.07x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.57112 | 73.42 | -0.49% | 1.95x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5621 | 73.19 | -0.04% | 3.88x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 63.01 | 70.23 | -0.08% | 2.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.257 | 61.73 | -0.40% | 1.24x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.280443 | 61.70 | +0.09% | 5.18x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | WLD/USD | 0.2244 | 60.95 | +0.40% | 1.72x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0459023 | 53.04 | -0.04% | 0.68x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD | 0.5761 | 48.61 | -0.14% | 1.50x | WEAK 44/100 | HIGH 61/100 | Watch |
| 12 | AUD/USD | 0.64715 | 45.59 | +0.05% | 1.33x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.0565 | 70.54 | +3.10% | 2.44x | 3270 | STRONG 80/100 | VERY_HIGH 82/100 | Watch |
| 2 | XMR/USD ⭐ | 363.73 | 63.98 | +0.67% | 2.22x | 12881 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
