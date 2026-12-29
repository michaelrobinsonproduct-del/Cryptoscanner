# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:22:28.953447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52432153296
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5435fc4be19ffdae3b66b95c8fb6cda9adaeb4d9 (atomic ledger/results publication)
**Ledger generation:** 5741 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10904 | 69.679 | 54.174 | +2.28% | +0.10% | 5.02x | 9.2 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003525 | 67.566 | 55.864 | +0.89% | -0.45% | 2.40x | 2.8 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04564 | 56.182 | 41.620 | +0.44% | -0.09% | 3.10x | 4.4 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 37.061 | 50.041 | 57.528 | +0.94% | -1.11% | 0.81x | 8.1 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04099 | 46.708 | 44.286 | +0.37% | -0.20% | 1.34x | 2.4 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05495 | 46.362 | 42.380 | +0.83% | +0.85% | 0.97x | 9.1 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.125 | 43.176 | 40.293 | +0.48% | -0.08% | 1.33x | 8.0 | 2026-12-29T02:22:20.248477+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 57.528 | 37.061 | -1.11% | 0.81x |
| 2 | PUMP/USD | 55.864 | 0.003525 | -0.45% | 2.40x |
| 3 | ALGO/USD | 54.174 | 0.10904 | +0.10% | 5.02x |
| 4 | NIGHT/USD | 44.286 | 0.04099 | -0.20% | 1.34x |
| 5 | STRK/USD | 42.380 | 0.05495 | +0.85% | 0.97x |
| 6 | HBAR/USD | 41.620 | 0.04564 | -0.09% | 3.10x |
| 7 | ENA/USD | 40.293 | 0.125 | -0.08% | 1.33x |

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

- Persisted scans: 5741; predictions: 55001; observations: 3466925.
- Matured sampled outcomes across 1/6/24/48h: 167802; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1136 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52432153296 · **Generation:** 5741 · **Legacy run:** 52432153296
**Main quote time:** 2026-12-29T02:22:28.953447+00:00 · **Legacy report time:** 2026-12-29T02:23:01.797685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10904 | 69.68 | +0.10% | 5.02x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.003525 | 67.57 | -0.45% | 2.40x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | HBAR/USD | 0.04564 | 56.18 | -0.09% | 3.10x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 37.061 | 50.04 | -1.11% | 0.81x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | NIGHT/USD | 0.04099 | 46.71 | -0.20% | 1.34x | WEAK 43/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.05495 | 46.36 | +0.85% | 0.97x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.125 | 43.18 | -0.08% | 1.33x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10904 | 65.34 | +0.10% | 5.02x | 6328 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 68.99 | 51.06 | +0.15% | 1.03x | 10625 | MODERATE 51/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
