# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:23:05.064954+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47779306248
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5425a2755717cf28bf9936bb23ca1071831ea068 (atomic ledger/results publication)
**Ledger generation:** 3364 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.754 | 93.621 | 83.529 | +5.49% | -0.98% | 8.46x | 8.1 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 310.8 | 89.999 | 78.879 | +4.21% | +0.05% | 2.09x | 11.3 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.729e-06 | 89.696 | 92.174 | +6.27% | +0.46% | 0.52x | 13.4 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1496.98 | 85.853 | 87.362 | +4.63% | +0.00% | 0.85x | 0.1 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 48113.5 | 78.181 | 81.062 | +3.72% | +0.03% | 0.70x | 0.0 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 159.0516 | 73.809 | 67.992 | +2.50% | -0.09% | 1.63x | 9.1 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79472 | 72.775 | 78.161 | +3.32% | +0.38% | 0.27x | 0.1 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 62.18 | 70.785 | 65.986 | +1.68% | +0.50% | 1.23x | 1.6 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501068 | 66.109 | 70.487 | +2.26% | +0.04% | 0.54x | 0.7 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | STRK/USD | 0.06134 | 65.700 | 69.308 | +4.96% | -1.02% | 1.15x | 40.9 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.0503 | 64.550 | 57.078 | +0.84% | +0.42% | 1.54x | 4.0 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRX/USD | 0.265582 | 64.103 | 57.294 | +0.67% | +0.06% | 1.65x | 3.0 | 2026-12-07T08:22:58.917056+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 92.174 | 3.729e-06 | +0.46% | 0.52x |
| 2 | ETH/USD | 87.362 | 1496.98 | +0.00% | 0.85x |
| 3 | VVV/USD | 83.529 | 24.754 | -0.98% | 8.46x |
| 4 | XBT/USD | 81.062 | 48113.5 | +0.03% | 0.70x |
| 5 | XMR/USD | 78.879 | 310.8 | +0.05% | 2.09x |
| 6 | XRP/USD | 78.161 | 0.79472 | +0.38% | 0.27x |
| 7 | XDG/USD | 70.487 | 0.0501068 | +0.04% | 0.54x |
| 8 | STRK/USD | 69.308 | 0.06134 | -1.02% | 1.15x |
| 9 | TAO/USD | 67.992 | 159.0516 | -0.09% | 1.63x |
| 10 | SOL/USD | 65.986 | 62.18 | +0.50% | 1.23x |
| 11 | TRX/USD | 57.294 | 0.265582 | +0.06% | 1.65x |
| 12 | HBAR/USD | 57.078 | 0.0503 | +0.42% | 1.54x |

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

- Persisted scans: 3364; predictions: 31292; observations: 2040376.
- Matured sampled outcomes across 1/6/24/48h: 88610; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47779306248 · **Generation:** 3364 · **Legacy run:** 47779306248
**Main quote time:** 2026-12-07T08:23:05.064954+00:00 · **Legacy report time:** 2026-12-07T08:23:38.344924+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.754 | 93.62 | -0.98% | 8.46x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 310.8 | 90.00 | +0.05% | 2.09x | STRONG 95/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.729e-06 | 89.70 | +0.46% | 0.52x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1496.98 | 85.85 | +0.00% | 0.85x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 48113.5 | 78.18 | +0.03% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 159.0516 | 73.81 | -0.09% | 1.63x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.79472 | 72.78 | +0.38% | 0.27x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD ⭐ | 62.18 | 70.79 | +0.50% | 1.23x | STRONG 80/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0501068 | 66.11 | +0.04% | 0.54x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | STRK/USD | 0.06134 | 65.70 | -1.02% | 1.15x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 11 | HBAR/USD | 0.0503 | 64.55 | +0.42% | 1.54x | STRONG 77/100 | HIGH 55/100 | Watch |
| 12 | TRX/USD | 0.265582 | 64.10 | +0.06% | 1.65x | MODERATE 67/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 311.29 | 89.50 | +0.05% | 2.09x | 13770 | STRONG 95/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD ⭐ | 62.16 | 71.02 | +0.50% | 1.23x | 51102 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
