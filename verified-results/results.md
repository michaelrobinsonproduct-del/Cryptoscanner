# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T00:49:23.468414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47238337857
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2e3431bd9b8f8d7f3adbc30eceb8d5dc6acb4ff0 (atomic ledger/results publication)
**Ledger generation:** 2930 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0570311 | 78.612 | 63.332 | +1.23% | +0.06% | 3.63x | 0.5 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 8.66982 | 74.351 | 59.431 | +0.98% | -0.02% | 3.53x | 4.9 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09667 | 73.935 | 69.936 | +2.87% | +1.47% | 0.66x | 10.4 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | BNB/USD | 521.53 | 67.348 | 57.639 | +0.60% | -0.28% | 2.11x | 3.1 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 69.34 | 63.412 | 61.006 | +0.96% | +0.17% | 1.15x | 1.4 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6568 | 63.362 | 60.800 | +1.05% | +0.11% | 1.20x | 3.0 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.26869 | 61.910 | 46.037 | +0.61% | +0.17% | 3.38x | 3.4 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.117484 | 60.239 | 58.415 | +0.54% | +0.05% | 1.16x | 0.8 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.86086 | 58.108 | 64.194 | +1.32% | -0.03% | 0.41x | 0.1 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.0508 | 56.760 | 60.505 | +1.62% | +0.44% | 0.41x | 3.9 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.343e-06 | 55.899 | 59.418 | +0.84% | -0.30% | 0.80x | 3.0 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XBT/USD | 52976 | 54.436 | 57.847 | +0.41% | -0.38% | 0.85x | 0.0 | 2026-12-04T00:49:16.934636+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.936 | 0.09667 | +1.47% | 0.66x |
| 2 | XRP/USD | 64.194 | 0.86086 | -0.03% | 0.41x |
| 3 | XDG/USD | 63.332 | 0.0570311 | +0.06% | 3.63x |
| 4 | SOL/USD | 61.006 | 69.34 | +0.17% | 1.15x |
| 5 | SUI/USD | 60.800 | 0.6568 | +0.11% | 1.20x |
| 6 | HBAR/USD | 60.505 | 0.0508 | +0.44% | 0.41x |
| 7 | LINK/USD | 59.431 | 8.66982 | -0.02% | 3.53x |
| 8 | PEPE/USD | 59.418 | 3.343e-06 | -0.30% | 0.80x |
| 9 | XLM/USD | 58.415 | 0.117484 | +0.05% | 1.16x |
| 10 | XBT/USD | 57.847 | 52976 | -0.38% | 0.85x |
| 11 | BNB/USD | 57.639 | 521.53 | -0.28% | 2.11x |
| 12 | ONDO/USD | 46.037 | 0.26869 | +0.17% | 3.38x |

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

- Persisted scans: 2930; predictions: 26837; observations: 1777331.
- Matured sampled outcomes across 1/6/24/48h: 73903; gap abstentions: 28820. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47238337857 · **Generation:** 2930 · **Legacy run:** 47238337857
**Main quote time:** 2026-12-04T00:49:23.468414+00:00 · **Legacy report time:** 2026-12-04T00:50:22.983579+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0570311 | 78.61 | +0.06% | 3.63x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 8.66982 | 74.35 | -0.02% | 3.53x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.09667 | 73.93 | +1.47% | 0.66x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | BNB/USD | 521.53 | 67.35 | -0.28% | 2.11x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 69.34 | 63.41 | +0.17% | 1.15x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.6568 | 63.36 | +0.11% | 1.20x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | ONDO/USD | 0.26869 | 61.91 | +0.17% | 3.38x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD | 0.117484 | 60.24 | +0.05% | 1.16x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.86086 | 58.11 | -0.03% | 0.41x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.0508 | 56.76 | +0.44% | 0.41x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.343e-06 | 55.90 | -0.30% | 0.80x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | XBT/USD | 52976 | 54.44 | -0.38% | 0.85x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 8.66982 | 65.65 | +0.19% | 3.37x | 18146 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
