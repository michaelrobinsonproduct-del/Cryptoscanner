# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T05:00:30.438554+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48716720278
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f56dfd3a6de7ad0c02c1584c2cf36554ddd74e60 (atomic ledger/results publication)
**Ledger generation:** 3760 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.121477 | 77.774 | 74.784 | +3.57% | +0.13% | 1.23x | 3.7 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09999 | 75.946 | 74.865 | +3.55% | +0.26% | 0.98x | 10.0 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 353.54 | 73.269 | 60.350 | +2.93% | +0.87% | 1.86x | 24.1 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78379 | 65.637 | 57.803 | +0.45% | +0.00% | 1.78x | 0.6 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04358 | 64.626 | 54.659 | +3.42% | +1.82% | 1.09x | 23.0 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0473621 | 62.503 | 48.573 | +1.00% | -0.21% | 2.95x | 1.1 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 36.49 | 57.410 | 62.566 | +1.28% | -0.44% | 0.70x | 2.7 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.102815 | 49.710 | 48.134 | +2.50% | +0.25% | 1.03x | 17.4 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0415 | 46.258 | 52.208 | +0.65% | -0.17% | 0.49x | 2.4 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5755 | 45.599 | 55.745 | +0.93% | -0.09% | 0.03x | 1.7 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0887 | 43.007 | 49.005 | +2.78% | -0.11% | 0.46x | 22.6 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.125264 | 42.770 | 44.002 | +0.79% | -0.28% | 1.02x | 4.6 | 2026-12-11T05:00:21.285840+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 74.865 | 0.09999 | +0.26% | 0.98x |
| 2 | XLM/USD | 74.784 | 0.121477 | +0.13% | 1.23x |
| 3 | LTC/USD | 62.566 | 36.49 | -0.44% | 0.70x |
| 4 | XMR/USD | 60.350 | 353.54 | +0.87% | 1.86x |
| 5 | XRP/USD | 57.803 | 0.78379 | +0.00% | 1.78x |
| 6 | SUI/USD | 55.745 | 0.5755 | -0.09% | 0.03x |
| 7 | STRK/USD | 54.659 | 0.04358 | +1.82% | 1.09x |
| 8 | NIGHT/USD | 52.208 | 0.0415 | -0.17% | 0.49x |
| 9 | FET/USD | 49.005 | 0.0887 | -0.11% | 0.46x |
| 10 | XDG/USD | 48.573 | 0.0473621 | -0.21% | 2.95x |
| 11 | CAP/USD | 48.134 | 0.102815 | +0.25% | 1.03x |
| 12 | ADA/USD | 44.002 | 0.125264 | -0.28% | 1.02x |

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

- Persisted scans: 3760; predictions: 35374; observations: 2276303.
- Matured sampled outcomes across 1/6/24/48h: 100619; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 685 (sampled only; not a success-rate estimate).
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

**Writer:** 48716720278 · **Generation:** 3760 · **Legacy run:** 48716720278
**Main quote time:** 2026-12-11T05:00:30.438554+00:00 · **Legacy report time:** 2026-12-11T05:01:22.139616+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121477 | 77.77 | +0.13% | 1.23x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | ALGO/USD | 0.09999 | 75.95 | +0.26% | 0.98x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD ⭐ | 353.54 | 73.27 | +0.87% | 1.86x | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 4 | XRP/USD | 0.78379 | 65.64 | +0.00% | 1.78x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD ⭐ | 0.04358 | 64.63 | +1.82% | 1.09x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 6 | XDG/USD | 0.0473621 | 62.50 | -0.21% | 2.95x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 36.49 | 57.41 | -0.44% | 0.70x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CAP/USD ⭐ | 0.102815 | 49.71 | +0.25% | 1.03x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.0415 | 46.26 | -0.17% | 0.49x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5755 | 45.60 | -0.09% | 0.03x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | FET/USD | 0.0887 | 43.01 | -0.11% | 0.46x | WEAK 17/100 | EXTREME 88/100 | Do nothing |
| 12 | ADA/USD | 0.125264 | 42.77 | -0.28% | 1.02x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121658 | 87.78 | +0.13% | 1.23x | 8415 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 353.64 | 76.75 | +0.87% | 1.86x | 8169 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.04356 | 75.58 | +1.82% | 1.09x | 7705 | STRONG 78/100 | HIGH 68/100 | Watch |
| 4 | CAP/USD ⭐ | 0.102592 | 55.79 | +0.25% | 1.03x | 9710 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XLM/USD, XMR/USD, STRK/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
