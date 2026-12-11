# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T23:40:08.231615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48898986066
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7f2222f121a2e6a0667be1655743402ea3352994 (atomic ledger/results publication)
**Ledger generation:** 3844 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1019 | 92.794 | 89.785 | +5.53% | +0.67% | 0.96x | 7.9 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LTC/USD | 38.68 | 92.190 | 97.413 | +7.36% | +0.26% | 0.35x | 5.2 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XLM/USD | 0.12384 | 85.446 | 91.193 | +5.58% | +0.26% | 0.30x | 3.6 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025893 | 81.684 | 72.139 | +11.56% | +1.06% | 1.42x | 7.7 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XPL/USD | 0.02507 | 79.847 | 76.201 | +6.50% | +0.04% | 1.34x | 4.0 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TAO/USD | 146.106 | 59.621 | 58.675 | +1.00% | +0.39% | 0.90x | 1.7 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DOT/USD | 0.542 | 59.245 | 45.233 | +1.67% | +0.04% | 2.38x | 1.8 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ADA/USD | 0.124987 | 51.665 | 46.735 | +0.57% | +0.08% | 1.45x | 6.0 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BCH/USD | 188.43 | 50.221 | 59.987 | +3.69% | -0.12% | 0.08x | 5.8 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.047205 | 46.366 | 53.172 | +0.66% | -0.04% | 0.34x | 0.5 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 444.94 | 43.439 | 42.439 | +1.04% | +0.15% | 1.03x | 2.2 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 12 | PAXG/USD | 3702.23 | 43.042 | 51.281 | +1.47% | -0.01% | 0.18x | 0.7 | 2026-12-11T23:40:01.464427+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.413 | 38.68 | +0.26% | 0.35x |
| 2 | XLM/USD | 91.193 | 0.12384 | +0.26% | 0.30x |
| 3 | ALGO/USD | 89.785 | 0.1019 | +0.67% | 0.96x |
| 4 | XPL/USD | 76.201 | 0.02507 | +0.04% | 1.34x |
| 5 | SENT/USD | 72.139 | 0.025893 | +1.06% | 1.42x |
| 6 | BCH/USD | 59.987 | 188.43 | -0.12% | 0.08x |
| 7 | TAO/USD | 58.675 | 146.106 | +0.39% | 0.90x |
| 8 | XDG/USD | 53.172 | 0.047205 | -0.04% | 0.34x |
| 9 | PAXG/USD | 51.281 | 3702.23 | -0.01% | 0.18x |
| 10 | ADA/USD | 46.735 | 0.124987 | +0.08% | 1.45x |
| 11 | DOT/USD | 45.233 | 0.542 | +0.04% | 2.38x |
| 12 | BNB/USD | 42.439 | 444.94 | +0.15% | 1.03x |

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

- Persisted scans: 3844; predictions: 36379; observations: 2326529.
- Matured sampled outcomes across 1/6/24/48h: 104671; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 757 (sampled only; not a success-rate estimate).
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

**Writer:** 48898986066 · **Generation:** 3844 · **Legacy run:** 48898986066
**Main quote time:** 2026-12-11T23:40:08.231615+00:00 · **Legacy report time:** 2026-12-11T23:40:41.927995+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1019 | 92.79 | +0.67% | 0.96x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD | 38.68 | 92.19 | +0.26% | 0.35x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | XLM/USD | 0.12384 | 85.45 | +0.26% | 0.30x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | SENT/USD ⭐ | 0.025893 | 81.68 | +1.06% | 1.42x | STRONG 96/100 | HIGH 67/100 | Watch |
| 5 | XPL/USD | 0.02507 | 79.85 | +0.04% | 1.34x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | TAO/USD | 146.106 | 59.62 | +0.39% | 0.90x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | DOT/USD | 0.542 | 59.25 | +0.04% | 2.38x | STRONG 75/100 | HIGH 60/100 | Watch |
| 8 | ADA/USD | 0.124987 | 51.66 | +0.08% | 1.45x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | BCH/USD | 188.43 | 50.22 | -0.12% | 0.08x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XDG/USD | 0.047205 | 46.37 | -0.04% | 0.34x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 444.94 | 43.44 | +0.15% | 1.03x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 12 | PAXG/USD | 3702.23 | 43.04 | -0.01% | 0.18x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025893 | 77.34 | +1.06% | 1.42x | 5585 | STRONG 94/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
