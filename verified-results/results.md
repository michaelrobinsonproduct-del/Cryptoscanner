# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:32:38.887269+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49297521443
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8474411f26a2cded208ea8dcf39c0bee1c3f3b09 (atomic ledger/results publication)
**Ledger generation:** 4114 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 154.169 | 85.074 | 74.985 | +3.98% | -0.25% | 2.13x | 4.3 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.0074 | 83.282 | 70.695 | +9.47% | -0.40% | 2.46x | 27.1 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.3763 | 81.280 | 60.011 | +6.75% | +2.50% | 1.88x | 40.0 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.15 | 65.056 | 62.169 | +1.14% | +0.57% | 1.00x | 1.6 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1035 | 65.047 | 49.078 | +2.78% | +0.19% | 8.03x | 19.4 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02499 | 55.473 | 54.764 | +4.43% | +0.04% | 1.05x | 16.0 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8047 | 55.434 | 67.046 | +9.83% | -2.84% | 1.26x | 23.6 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5597 | 52.283 | 36.027 | +0.61% | +0.25% | 7.05x | 1.8 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.0475 | 50.680 | 35.785 | +0.61% | -0.02% | 2.73x | 2.1 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 10 | UNI/USD | 4.0253 | 45.817 | 48.118 | +1.76% | +0.42% | 0.56x | 6.0 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2415 | 45.409 | 46.666 | +2.63% | -0.12% | 0.94x | 8.3 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.277727 | 43.325 | 38.695 | +0.55% | -0.01% | 1.47x | 1.0 | 2026-12-14T13:32:30.147601+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 74.985 | 154.169 | -0.25% | 2.13x |
| 2 | MON/USD | 70.695 | 0.0074 | -0.40% | 2.46x |
| 3 | TRUMP/USD | 67.046 | 0.8047 | -2.84% | 1.26x |
| 4 | HYPE/USD | 62.169 | 62.15 | +0.57% | 1.00x |
| 5 | ICNT/USD | 60.011 | 0.3763 | +2.50% | 1.88x |
| 6 | XDC/USD | 54.764 | 0.02499 | +0.04% | 1.05x |
| 7 | ENA/USD | 49.078 | 0.1035 | +0.19% | 8.03x |
| 8 | UNI/USD | 48.118 | 4.0253 | +0.42% | 0.56x |
| 9 | TIA/USD | 46.666 | 0.2415 | -0.12% | 0.94x |
| 10 | TRX/USD | 38.695 | 0.277727 | -0.01% | 1.47x |
| 11 | DOT/USD | 36.027 | 0.5597 | +0.25% | 7.05x |
| 12 | HBAR/USD | 35.785 | 0.0475 | -0.02% | 2.73x |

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

- Persisted scans: 4114; predictions: 39541; observations: 2488984.
- Matured sampled outcomes across 1/6/24/48h: 117320; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49297521443 · **Generation:** 4114 · **Legacy run:** 49297521443
**Main quote time:** 2026-12-14T13:32:38.887269+00:00 · **Legacy report time:** 2026-12-14T13:33:37.190031+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 154.169 | 85.07 | -0.25% | 2.13x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.0074 | 83.28 | -0.40% | 2.46x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | ICNT/USD ⭐ | 0.3763 | 81.28 | +2.50% | 1.88x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD ⭐ | 62.15 | 65.06 | +0.57% | 1.00x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1035 | 65.05 | +0.19% | 8.03x | STRONG 83/100 | HIGH 61/100 | Watch |
| 6 | XDC/USD | 0.02499 | 55.47 | +0.04% | 1.05x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 7 | TRUMP/USD | 0.8047 | 55.43 | -2.84% | 1.26x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | DOT/USD | 0.5597 | 52.28 | +0.25% | 7.05x | STRONG 81/100 | HIGH 60/100 | Watch |
| 9 | HBAR/USD | 0.0475 | 50.68 | -0.02% | 2.73x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 10 | UNI/USD | 4.0253 | 45.82 | +0.42% | 0.56x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | TIA/USD | 0.2415 | 45.41 | -0.12% | 0.94x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | TRX/USD | 0.277727 | 43.32 | -0.01% | 1.47x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3753 | 84.00 | +2.50% | 1.88x | 6614 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1035 | 65.38 | +0.19% | 8.03x | 2143 | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.15 | 60.96 | +0.57% | 1.00x | 10199 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ICNT/USD, HYPE/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
