# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T05:09:56.776587+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48717932147
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 811811e287c82c6f5c9447f2d5166541c6aaa4fd (atomic ledger/results publication)
**Ledger generation:** 3761 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.120816 | 75.762 | 70.610 | +3.00% | +0.11% | 1.46x | 3.9 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09946 | 70.180 | 70.996 | +3.00% | -0.21% | 1.02x | 10.1 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XMR/USD | 347.63 | 66.341 | 52.687 | +1.21% | +0.43% | 2.15x | 15.2 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0473633 | 62.701 | 48.956 | +1.00% | -0.01% | 2.38x | 0.1 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78304 | 60.377 | 57.385 | +0.35% | +0.11% | 1.24x | 0.1 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04306 | 55.788 | 52.705 | +2.18% | +0.70% | 0.96x | 9.3 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 36.5 | 55.102 | 61.390 | +1.30% | +0.08% | 0.33x | 5.5 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.10285 | 52.532 | 54.252 | +2.54% | +0.02% | 0.82x | 5.5 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04155 | 47.934 | 53.111 | +0.78% | -0.05% | 0.51x | 2.4 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.576 | 47.189 | 56.359 | +1.02% | +0.00% | 0.08x | 1.7 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.125226 | 46.322 | 44.721 | +0.76% | +0.07% | 1.12x | 2.4 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 12 | FET/USD | 0.0884 | 39.348 | 46.501 | +2.43% | -0.56% | 0.57x | 22.7 | 2026-12-11T05:09:49.886318+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 70.996 | 0.09946 | -0.21% | 1.02x |
| 2 | XLM/USD | 70.610 | 0.120816 | +0.11% | 1.46x |
| 3 | LTC/USD | 61.390 | 36.5 | +0.08% | 0.33x |
| 4 | XRP/USD | 57.385 | 0.78304 | +0.11% | 1.24x |
| 5 | SUI/USD | 56.359 | 0.576 | +0.00% | 0.08x |
| 6 | CAP/USD | 54.252 | 0.10285 | +0.02% | 0.82x |
| 7 | NIGHT/USD | 53.111 | 0.04155 | -0.05% | 0.51x |
| 8 | STRK/USD | 52.705 | 0.04306 | +0.70% | 0.96x |
| 9 | XMR/USD | 52.687 | 347.63 | +0.43% | 2.15x |
| 10 | XDG/USD | 48.956 | 0.0473633 | -0.01% | 2.38x |
| 11 | FET/USD | 46.501 | 0.0884 | -0.56% | 0.57x |
| 12 | ADA/USD | 44.721 | 0.125226 | +0.07% | 1.12x |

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

- Persisted scans: 3761; predictions: 35386; observations: 2276897.
- Matured sampled outcomes across 1/6/24/48h: 100657; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 686 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48717932147 · **Generation:** 3761 · **Legacy run:** 48717932147
**Main quote time:** 2026-12-11T05:09:56.776587+00:00 · **Legacy report time:** 2026-12-11T05:10:36.712717+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.120816 | 75.76 | +0.11% | 1.46x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.09946 | 70.18 | -0.21% | 1.02x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 3 | XMR/USD | 347.63 | 66.34 | +0.43% | 2.15x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0473633 | 62.70 | -0.01% | 2.38x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78304 | 60.38 | +0.11% | 1.24x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 6 | STRK/USD | 0.04306 | 55.79 | +0.70% | 0.96x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 36.5 | 55.10 | +0.08% | 0.33x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.10285 | 52.53 | +0.02% | 0.82x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.04155 | 47.93 | -0.05% | 0.51x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.576 | 47.19 | +0.00% | 0.08x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.125226 | 46.32 | +0.07% | 1.12x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 12 | FET/USD | 0.0884 | 39.35 | -0.56% | 0.57x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04155 | 54.93 | +0.22% | 1.36x | 28686 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
