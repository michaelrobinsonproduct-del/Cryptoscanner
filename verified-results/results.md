# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:58:01.632330+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49544747930
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a38b8308d7c11e2778d6e8b922d7860106209b61 (atomic ledger/results publication)
**Ledger generation:** 4246 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10014 | 111.043 | 93.787 | +10.04% | +0.45% | 3.10x | 10.0 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SAPIEN/USD | 0.04247 | 100.396 | 74.453 | +10.54% | +2.19% | 3.80x | 4.7 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | QNT/USD | 116.86 | 100.055 | 79.362 | +5.10% | +1.14% | 3.21x | 6.0 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 149.9957 | 90.311 | 79.865 | +3.92% | +1.26% | 1.42x | 5.2 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.122513 | 88.155 | 71.911 | +4.09% | +0.25% | 3.51x | 7.8 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ENA/USD | 0.1051 | 87.480 | 78.022 | +5.63% | +0.38% | 1.76x | 9.5 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | HYPE/USD | 62.74 | 85.542 | 74.318 | +2.99% | +1.65% | 1.30x | 3.2 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3497 | 84.258 | 68.724 | +2.36% | +0.11% | 3.48x | 5.5 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 9 | INJ/USD | 4.863 | 83.425 | 75.748 | +5.19% | +1.27% | 1.13x | 6.2 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1403.42 | 81.244 | 64.549 | +1.44% | +0.34% | 2.70x | 1.0 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.7565 | 80.093 | 65.377 | +1.49% | -0.06% | 6.61x | 0.1 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03619 | 78.070 | 83.011 | +5.17% | -0.44% | 0.73x | 5.5 | 2026-12-15T12:57:52.713866+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.787 | 0.10014 | +0.45% | 3.10x |
| 2 | NIGHT/USD | 83.011 | 0.03619 | -0.44% | 0.73x |
| 3 | TAO/USD | 79.865 | 149.9957 | +1.26% | 1.42x |
| 4 | QNT/USD | 79.362 | 116.86 | +1.14% | 3.21x |
| 5 | ENA/USD | 78.022 | 0.1051 | +0.38% | 1.76x |
| 6 | INJ/USD | 75.748 | 4.863 | +1.27% | 1.13x |
| 7 | SAPIEN/USD | 74.453 | 0.04247 | +2.19% | 3.80x |
| 8 | HYPE/USD | 74.318 | 62.74 | +1.65% | 1.30x |
| 9 | ADA/USD | 71.911 | 0.122513 | +0.25% | 3.51x |
| 10 | NEAR/USD | 68.724 | 2.3497 | +0.11% | 3.48x |
| 11 | XRP/USD | 65.377 | 0.7565 | -0.06% | 6.61x |
| 12 | ETH/USD | 64.549 | 1403.42 | +0.34% | 2.70x |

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

- Persisted scans: 4246; predictions: 40864; observations: 2568192.
- Matured sampled outcomes across 1/6/24/48h: 121637; gap abstentions: 37293. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49544747930 · **Generation:** 4246 · **Legacy run:** 49544747930
**Main quote time:** 2026-12-15T12:58:01.632330+00:00 · **Legacy report time:** 2026-12-15T12:58:30.000733+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10014 | 111.04 | +0.45% | 3.10x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SAPIEN/USD | 0.04247 | 100.40 | +2.19% | 3.80x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 116.86 | 100.05 | +1.14% | 3.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 149.9957 | 90.31 | +1.26% | 1.42x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD ⭐ | 0.122513 | 88.15 | +0.25% | 3.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ENA/USD ⭐ | 0.1051 | 87.48 | +0.38% | 1.76x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 62.74 | 85.54 | +1.65% | 1.30x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.3497 | 84.26 | +0.11% | 3.48x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | INJ/USD ⭐ | 4.863 | 83.42 | +1.27% | 1.13x | STRONG 87/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1403.42 | 81.24 | +0.34% | 2.70x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD | 0.7565 | 80.09 | -0.06% | 6.61x | STRONG 70/100 | HIGH 61/100 | Watch |
| 12 | NIGHT/USD | 0.03619 | 78.07 | -0.44% | 0.73x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09972 | 94.55 | +0.45% | 3.10x | 10022 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 116.61 | 94.38 | +1.14% | 3.21x | 7057 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD | 3.9433 | 92.68 | +0.45% | 3.80x | 9208 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.122513 | 90.18 | +0.25% | 3.51x | 7567 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 149.9957 | 89.65 | +1.26% | 1.42x | 12412 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.0024 | 88.99 | +0.92% | 3.29x | 4484 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | STRK/USD | 0.047 | 88.45 | +0.54% | 3.21x | 8404 | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 8 | DOT/USD | 0.5616 | 88.40 | +0.72% | 7.57x | 11499 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 9 | PEARL/USD | 1.51 | 87.26 | +0.20% | 1.44x | 6838 | STRONG 89/100 | HIGH 60/100 | Watch |
| 10 | HYPE/USD ⭐ | 62.7 | 86.82 | +1.65% | 1.30x | 17314 | STRONG 88/100 | HIGH 55/100 | Watch |
| 11 | ENA/USD ⭐ | 0.1049 | 82.18 | +0.38% | 1.76x | 4322 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 12 | INJ/USD ⭐ | 4.863 | 81.84 | +1.27% | 1.13x | 5716 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, QNT/USD, TAO/USD, ADA/USD, ENA/USD, HYPE/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
