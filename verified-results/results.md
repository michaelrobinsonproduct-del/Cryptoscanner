# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T02:33:43.769073+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47251977577
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bef31106cf7c587449ac7d9b19d9863c900d7183 (atomic ledger/results publication)
**Ledger generation:** 2939 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09733 | 70.487 | 74.369 | +3.58% | -0.83% | 1.03x | 11.3 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 949.49 | 56.993 | 58.645 | +0.66% | +0.63% | 0.52x | 1.9 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6544 | 55.944 | 58.211 | +0.68% | +0.02% | 0.77x | 3.1 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ADA/USD | 0.141235 | 53.354 | 54.453 | +0.44% | +0.09% | 0.85x | 7.2 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.05018 | 52.908 | 52.020 | +0.38% | +0.18% | 1.00x | 4.0 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.829 | 52.512 | 46.528 | +1.28% | -0.25% | 1.73x | 8.4 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.85211 | 51.747 | 56.574 | +0.29% | -0.08% | 0.56x | 0.9 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.056509 | 49.916 | 56.763 | +0.30% | -0.23% | 0.43x | 0.7 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.5641 | 48.136 | 49.296 | +0.51% | +0.16% | 0.80x | 5.1 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002607 | 45.679 | 53.514 | +0.42% | +0.00% | 0.22x | 7.7 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SHX/USD | 0.003214 | 40.732 | 30.964 | +0.34% | -1.05% | 2.63x | 6.2 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | MORPHO/USD | 1.6217 | 38.378 | 37.845 | +0.44% | +0.10% | 1.00x | 4.7 | 2026-12-04T02:33:36.812139+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 74.369 | 0.09733 | -0.83% | 1.03x |
| 2 | ZEC/USD | 58.645 | 949.49 | +0.63% | 0.52x |
| 3 | SUI/USD | 58.211 | 0.6544 | +0.02% | 0.77x |
| 4 | XDG/USD | 56.763 | 0.056509 | -0.23% | 0.43x |
| 5 | XRP/USD | 56.574 | 0.85211 | -0.08% | 0.56x |
| 6 | ADA/USD | 54.453 | 0.141235 | +0.09% | 0.85x |
| 7 | PUMP/USD | 53.514 | 0.002607 | +0.00% | 0.22x |
| 8 | HBAR/USD | 52.020 | 0.05018 | +0.18% | 1.00x |
| 9 | PEARL/USD | 49.296 | 1.5641 | +0.16% | 0.80x |
| 10 | TRUMP/USD | 46.528 | 0.829 | -0.25% | 1.73x |
| 11 | MORPHO/USD | 37.845 | 1.6217 | +0.10% | 1.00x |
| 12 | SHX/USD | 30.964 | 0.003214 | -1.05% | 2.63x |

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

- Persisted scans: 2939; predictions: 26945; observations: 1782812.
- Matured sampled outcomes across 1/6/24/48h: 74096; gap abstentions: 29008. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47251977577 · **Generation:** 2939 · **Legacy run:** 47251977577
**Main quote time:** 2026-12-04T02:33:43.769073+00:00 · **Legacy report time:** 2026-12-04T02:34:28.066345+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09733 | 70.49 | -0.83% | 1.03x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD | 949.49 | 56.99 | +0.63% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 3 | SUI/USD | 0.6544 | 55.94 | +0.02% | 0.77x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD | 0.141235 | 53.35 | +0.09% | 0.85x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 5 | HBAR/USD | 0.05018 | 52.91 | +0.18% | 1.00x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 6 | TRUMP/USD | 0.829 | 52.51 | -0.25% | 1.73x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.85211 | 51.75 | -0.08% | 0.56x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.056509 | 49.92 | -0.23% | 0.43x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.5641 | 48.14 | +0.16% | 0.80x | WEAK 44/100 | HIGH 62/100 | Watch |
| 10 | PUMP/USD | 0.002607 | 45.68 | +0.00% | 0.22x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | SHX/USD | 0.003214 | 40.73 | -1.05% | 2.63x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | MORPHO/USD | 1.6217 | 38.38 | +0.10% | 1.00x | WEAK 44/100 | HIGH 62/100 | Watch |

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
