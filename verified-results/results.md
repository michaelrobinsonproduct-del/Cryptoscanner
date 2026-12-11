# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T07:19:43.766873+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48734703332
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a773556c2479532e057f014c47ab89fb344e1f13 (atomic ledger/results publication)
**Ledger generation:** 3770 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10154 | 90.251 | 88.146 | +5.16% | +1.75% | 0.33x | 5.9 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122424 | 79.278 | 82.022 | +4.37% | -0.16% | 0.80x | 4.7 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CAP/USD | 0.103298 | 71.131 | 56.834 | +2.98% | -0.14% | 4.21x | 6.0 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 36.63 | 67.370 | 65.292 | +1.67% | +0.16% | 1.13x | 2.7 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRX/USD | 0.269122 | 57.496 | 41.739 | +0.31% | +0.15% | 3.12x | 1.4 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0937 | 56.625 | 41.625 | +0.86% | +0.00% | 4.48x | 10.7 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 348.27 | 53.524 | 55.908 | +1.40% | -0.36% | 0.94x | 11.8 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | SENT/USD | 0.023675 | 42.052 | 42.556 | +2.00% | -0.50% | 1.20x | 4.6 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.124803 | 40.251 | 39.926 | +0.42% | -0.22% | 1.14x | 6.6 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04674 | 37.241 | 35.328 | +0.28% | +0.11% | 1.14x | 2.1 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4773 | 36.721 | 33.408 | +0.77% | +0.74% | 0.96x | 10.2 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0471251 | 35.366 | 44.418 | +0.49% | -0.02% | 0.10x | 2.2 | 2026-12-11T07:19:35.971141+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.146 | 0.10154 | +1.75% | 0.33x |
| 2 | XLM/USD | 82.022 | 0.122424 | -0.16% | 0.80x |
| 3 | LTC/USD | 65.292 | 36.63 | +0.16% | 1.13x |
| 4 | CAP/USD | 56.834 | 0.103298 | -0.14% | 4.21x |
| 5 | XMR/USD | 55.908 | 348.27 | -0.36% | 0.94x |
| 6 | XDG/USD | 44.418 | 0.0471251 | -0.02% | 0.10x |
| 7 | SENT/USD | 42.556 | 0.023675 | -0.50% | 1.20x |
| 8 | TRX/USD | 41.739 | 0.269122 | +0.15% | 3.12x |
| 9 | ENA/USD | 41.625 | 0.0937 | +0.00% | 4.48x |
| 10 | ADA/USD | 39.926 | 0.124803 | -0.22% | 1.14x |
| 11 | HBAR/USD | 35.328 | 0.04674 | +0.11% | 1.14x |
| 12 | PEARL/USD | 33.408 | 1.4773 | +0.74% | 0.96x |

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

- Persisted scans: 3770; predictions: 35491; observations: 2282254.
- Matured sampled outcomes across 1/6/24/48h: 101059; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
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

**Writer:** 48734703332 · **Generation:** 3770 · **Legacy run:** 48734703332
**Main quote time:** 2026-12-11T07:19:43.766873+00:00 · **Legacy report time:** 2026-12-11T07:20:20.397795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10154 | 90.25 | +1.75% | 0.33x | STRONG 85/100 | VERY_HIGH 70/100 | Watch |
| 2 | XLM/USD | 0.122424 | 79.28 | -0.16% | 0.80x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 3 | CAP/USD | 0.103298 | 71.13 | -0.14% | 4.21x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 36.63 | 67.37 | +0.16% | 1.13x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 5 | TRX/USD ⭐ | 0.269122 | 57.50 | +0.15% | 3.12x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | ENA/USD | 0.0937 | 56.62 | +0.00% | 4.48x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD ⭐ | 348.27 | 53.52 | -0.36% | 0.94x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 8 | SENT/USD | 0.023675 | 42.05 | -0.50% | 1.20x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ADA/USD | 0.124803 | 40.25 | -0.22% | 1.14x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | HBAR/USD | 0.04674 | 37.24 | +0.11% | 1.14x | WEAK 44/100 | HIGH 67/100 | Watch |
| 11 | PEARL/USD | 1.4773 | 36.72 | +0.74% | 0.96x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 12 | XDG/USD | 0.0471251 | 35.37 | -0.02% | 0.10x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10166 | 96.77 | +2.15% | 2.33x | 15509 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 348.14 | 56.73 | +1.09% | 1.49x | 8595 | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | TRX/USD ⭐ | 0.269122 | 52.65 | +0.16% | 5.87x | 4129 | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | AUD/USD | 0.64985 | 43.45 | +0.06% | 1.94x | 3262 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, TRX/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
