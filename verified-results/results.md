# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T21:49:37.264564+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48881411268
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5184cb9b5635902e3a68526fcc9ca4c229165399 (atomic ledger/results publication)
**Ledger generation:** 3835 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.88 | 96.457 | 97.428 | +7.91% | +0.78% | 0.51x | 5.1 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09982 | 91.991 | 74.626 | +3.38% | +0.47% | 11.80x | 8.0 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.121887 | 73.242 | 78.844 | +3.92% | -0.35% | 0.61x | 4.0 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SENT/USD | 0.0257 | 72.290 | 73.735 | +10.73% | -0.16% | 0.93x | 4.7 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PAXG/USD | 3704.7 | 67.271 | 52.210 | +1.54% | +0.01% | 3.11x | 0.0 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.577 | 60.155 | 61.605 | +1.19% | +0.24% | 0.73x | 3.5 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XAUT/USD | 3705.5 | 57.193 | 42.085 | +1.32% | +0.02% | 26.42x | 0.3 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TAO/USD | 145.8733 | 56.067 | 56.291 | +0.84% | -0.10% | 1.03x | 4.1 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | BCH/USD | 188.65 | 53.864 | 60.809 | +3.81% | -0.34% | 0.47x | 5.8 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5409 | 51.652 | 44.102 | +1.46% | +0.06% | 1.73x | 1.8 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | MODERATE 61/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0471821 | 46.694 | 53.724 | +0.61% | +0.11% | 0.24x | 0.6 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.669 | 42.470 | 42.679 | +1.54% | +0.02% | 0.97x | 5.3 | 2026-12-11T21:49:29.305003+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.428 | 38.88 | +0.78% | 0.51x |
| 2 | XLM/USD | 78.844 | 0.121887 | -0.35% | 0.61x |
| 3 | ALGO/USD | 74.626 | 0.09982 | +0.47% | 11.80x |
| 4 | SENT/USD | 73.735 | 0.0257 | -0.16% | 0.93x |
| 5 | SUI/USD | 61.605 | 0.577 | +0.24% | 0.73x |
| 6 | BCH/USD | 60.809 | 188.65 | -0.34% | 0.47x |
| 7 | TAO/USD | 56.291 | 145.8733 | -0.10% | 1.03x |
| 8 | XDG/USD | 53.724 | 0.0471821 | +0.11% | 0.24x |
| 9 | PAXG/USD | 52.210 | 3704.7 | +0.01% | 3.11x |
| 10 | DOT/USD | 44.102 | 0.5409 | +0.06% | 1.73x |
| 11 | AVAX/USD | 42.679 | 5.669 | +0.02% | 0.97x |
| 12 | XAUT/USD | 42.085 | 3705.5 | +0.02% | 26.42x |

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

- Persisted scans: 3835; predictions: 36271; observations: 2321126.
- Matured sampled outcomes across 1/6/24/48h: 104273; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 744 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48881411268 · **Generation:** 3835 · **Legacy run:** 48881411268
**Main quote time:** 2026-12-11T21:49:37.264564+00:00 · **Legacy report time:** 2026-12-11T21:50:13.438157+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.88 | 96.46 | +0.78% | 0.51x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09982 | 91.99 | +0.47% | 11.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD | 0.121887 | 73.24 | -0.35% | 0.61x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | SENT/USD | 0.0257 | 72.29 | -0.16% | 0.93x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 5 | PAXG/USD | 3704.7 | 67.27 | +0.01% | 3.11x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.577 | 60.15 | +0.24% | 0.73x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XAUT/USD | 3705.5 | 57.19 | +0.02% | 26.42x | STRONG 74/100 | HIGH 60/100 | Watch |
| 8 | TAO/USD | 145.8733 | 56.07 | -0.10% | 1.03x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | BCH/USD | 188.65 | 53.86 | -0.34% | 0.47x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DOT/USD | 0.5409 | 51.65 | +0.06% | 1.73x | MODERATE 61/100 | HIGH 60/100 | Watch |
| 11 | XDG/USD | 0.0471821 | 46.69 | +0.11% | 0.24x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.669 | 42.47 | +0.02% | 0.97x | WEAK 41/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09993 | 88.15 | +0.42% | 11.35x | 15704 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
