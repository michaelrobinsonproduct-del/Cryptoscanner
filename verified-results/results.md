# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T20:20:41.490156+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50147610924
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4fc6aa803b296f4e7cb37662cc2a323e9e75a46 (atomic ledger/results publication)
**Ledger generation:** 4522 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78796 | 118.269 | 99.111 | +7.54% | +0.83% | 3.09x | 1.8 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 365.44 | 109.634 | 96.504 | +6.36% | -0.37% | 2.89x | 6.0 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03518 | 107.310 | 92.168 | +8.21% | +0.03% | 4.08x | 5.7 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1491.51 | 96.260 | 99.966 | +9.77% | +0.06% | 0.60x | 0.1 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 58.03 | 96.021 | 99.138 | +7.17% | +0.49% | 0.45x | 1.7 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.894e-06 | 95.676 | 94.654 | +7.18% | +0.10% | 1.05x | 5.1 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 164.5682 | 94.707 | 98.009 | +8.83% | +0.30% | 0.52x | 4.0 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5756 | 93.357 | 98.263 | +9.24% | -0.03% | 0.53x | 3.5 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.130152 | 91.375 | 97.239 | +8.05% | +0.05% | 0.39x | 5.5 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10528 | 91.109 | 95.726 | +8.97% | +0.62% | 0.23x | 8.5 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.121394 | 89.792 | 96.872 | +7.03% | -0.10% | 0.34x | 6.3 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LINK/USD | 7.65459 | 89.257 | 98.138 | +10.04% | +0.11% | 0.06x | 3.7 | 2026-12-17T20:20:33.385217+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1491.51 | +0.06% | 0.60x |
| 2 | SOL/USD | 99.138 | 58.03 | +0.49% | 0.45x |
| 3 | XRP/USD | 99.111 | 0.78796 | +0.83% | 3.09x |
| 4 | SUI/USD | 98.263 | 0.5756 | -0.03% | 0.53x |
| 5 | LINK/USD | 98.138 | 7.65459 | +0.11% | 0.06x |
| 6 | TAO/USD | 98.009 | 164.5682 | +0.30% | 0.52x |
| 7 | ADA/USD | 97.239 | 0.130152 | +0.05% | 0.39x |
| 8 | XLM/USD | 96.872 | 0.121394 | -0.10% | 0.34x |
| 9 | XMR/USD | 96.504 | 365.44 | -0.37% | 2.89x |
| 10 | ALGO/USD | 95.726 | 0.10528 | +0.62% | 0.23x |
| 11 | PEPE/USD | 94.654 | 3.894e-06 | +0.10% | 1.05x |
| 12 | NIGHT/USD | 92.168 | 0.03518 | +0.03% | 4.08x |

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

- Persisted scans: 4522; predictions: 44136; observations: 2733177.
- Matured sampled outcomes across 1/6/24/48h: 131046; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50147610924 · **Generation:** 4522 · **Legacy run:** 50147610924
**Main quote time:** 2026-12-17T20:20:41.490156+00:00 · **Legacy report time:** 2026-12-17T20:21:09.988235+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78796 | 118.27 | +0.83% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 365.44 | 109.63 | -0.37% | 2.89x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03518 | 107.31 | +0.03% | 4.08x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1491.51 | 96.26 | +0.06% | 0.60x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 58.03 | 96.02 | +0.49% | 0.45x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.894e-06 | 95.68 | +0.10% | 1.05x | STRONG 83/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 164.5682 | 94.71 | +0.30% | 0.52x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5756 | 93.36 | -0.03% | 0.53x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.130152 | 91.38 | +0.05% | 0.39x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | ALGO/USD | 0.10528 | 91.11 | +0.62% | 0.23x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.121394 | 89.79 | -0.10% | 0.34x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 12 | LINK/USD | 7.65459 | 89.26 | +0.11% | 0.06x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78685 | 100.00 | +0.83% | 3.09x | 36613 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0474157 | 93.56 | +0.27% | 1.02x | 8578 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.891e-06 | 88.56 | +0.10% | 1.05x | 7302 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.07609 | 86.08 | +0.13% | 1.13x | 6367 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
