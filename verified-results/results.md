# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T05:56:51.957685+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50235159012
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7cb5cd9a8b2f53e3500928562c9cc8d038de3c1d (atomic ledger/results publication)
**Ledger generation:** 4561 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.37 | 78.362 | 63.841 | +1.38% | +0.11% | 2.40x | 1.6 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 26.319 | 68.892 | 49.815 | +0.89% | +0.82% | 3.90x | 8.4 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2564 | 67.028 | 61.133 | +1.19% | +0.30% | 1.44x | 4.4 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04294 | 64.935 | 68.952 | +5.40% | -0.85% | 1.03x | 11.7 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LINK/USD | 7.55916 | 62.756 | 63.581 | +1.48% | +0.39% | 0.72x | 3.5 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.0082 | 62.405 | 57.330 | +2.89% | -0.97% | 1.99x | 24.4 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5595 | 62.190 | 55.095 | +0.27% | -0.23% | 1.83x | 3.6 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.1036 | 54.737 | 60.737 | +1.51% | +0.03% | 0.39x | 9.7 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.279784 | 54.019 | 44.333 | +0.57% | -0.03% | 1.98x | 0.0 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2269 | 53.347 | 57.157 | +2.53% | +0.40% | 0.42x | 8.8 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5738 | 44.567 | 43.972 | +0.74% | -0.09% | 1.10x | 1.7 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03517 | 43.293 | 48.524 | +0.49% | +0.11% | 0.42x | 2.8 | 2026-12-18T05:56:45.123561+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 68.952 | 0.04294 | -0.85% | 1.03x |
| 2 | HYPE/USD | 63.841 | 63.37 | +0.11% | 2.40x |
| 3 | LINK/USD | 63.581 | 7.55916 | +0.39% | 0.72x |
| 4 | NEAR/USD | 61.133 | 2.2564 | +0.30% | 1.44x |
| 5 | ALGO/USD | 60.737 | 0.1036 | +0.03% | 0.39x |
| 6 | MON/USD | 57.330 | 0.0082 | -0.97% | 1.99x |
| 7 | WLD/USD | 57.157 | 0.2269 | +0.40% | 0.42x |
| 8 | SUI/USD | 55.095 | 0.5595 | -0.23% | 1.83x |
| 9 | VVV/USD | 49.815 | 26.319 | +0.82% | 3.90x |
| 10 | NIGHT/USD | 48.524 | 0.03517 | +0.11% | 0.42x |
| 11 | TRX/USD | 44.333 | 0.279784 | -0.03% | 1.98x |
| 12 | DOT/USD | 43.972 | 0.5738 | -0.09% | 1.10x |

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

- Persisted scans: 4561; predictions: 44601; observations: 2756538.
- Matured sampled outcomes across 1/6/24/48h: 133126; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50235159012 · **Generation:** 4561 · **Legacy run:** 50235159012
**Main quote time:** 2026-12-18T05:56:51.957685+00:00 · **Legacy report time:** 2026-12-18T05:57:29.949185+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.37 | 78.36 | +0.11% | 2.40x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 26.319 | 68.89 | +0.82% | 3.90x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2564 | 67.03 | +0.30% | 1.44x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.04294 | 64.93 | -0.85% | 1.03x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 5 | LINK/USD | 7.55916 | 62.76 | +0.39% | 0.72x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.0082 | 62.41 | -0.97% | 1.99x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 7 | SUI/USD | 0.5595 | 62.19 | -0.23% | 1.83x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD | 0.1036 | 54.74 | +0.03% | 0.39x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.279784 | 54.02 | -0.03% | 1.98x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | WLD/USD | 0.2269 | 53.35 | +0.40% | 0.42x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5738 | 44.57 | -0.09% | 1.10x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 12 | NIGHT/USD | 0.03517 | 43.29 | +0.11% | 0.42x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.37 | 71.27 | +0.11% | 2.40x | 16870 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.2564 | 61.88 | +0.30% | 1.44x | 12675 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
