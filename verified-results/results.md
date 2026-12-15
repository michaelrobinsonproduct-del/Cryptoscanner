# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T01:17:25.446149+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49436454080
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7182a4622610ac0a2e0950073fb0efb75f916123 (atomic ledger/results publication)
**Ledger generation:** 4184 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.74795 | 53.870 | 56.477 | +0.34% | +0.12% | 0.68x | 1.9 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1390.13 | 52.953 | 58.108 | +0.47% | +0.16% | 0.40x | 0.4 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XAUT/USD | 3660 | 48.824 | 34.438 | +0.36% | -0.12% | 2.97x | 0.3 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CAP/USD | 0.128853 | 48.773 | 32.462 | +0.33% | +0.26% | 6.21x | 14.8 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 39.75 | 48.727 | 54.955 | +0.35% | -0.28% | 0.52x | 5.0 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.0074 | 44.525 | 46.822 | +1.79% | +0.54% | 0.50x | 13.5 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.078 | 43.300 | 46.674 | +3.59% | -0.26% | 0.79x | 26.9 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | WEAK 17/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.09164 | 40.103 | 45.491 | +0.70% | -0.17% | 0.55x | 8.7 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | FIGHT/USD | 0.04195 | 35.866 | 33.534 | +1.97% | +0.24% | 1.11x | 28.6 | 2026-12-15T01:17:20.568538+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.108 | 1390.13 | +0.16% | 0.40x |
| 2 | XRP/USD | 56.477 | 0.74795 | +0.12% | 0.68x |
| 3 | LTC/USD | 54.955 | 39.75 | -0.28% | 0.52x |
| 4 | MON/USD | 46.822 | 0.0074 | +0.54% | 0.50x |
| 5 | USELESS/USD | 46.674 | 0.078 | -0.26% | 0.79x |
| 6 | ALGO/USD | 45.491 | 0.09164 | -0.17% | 0.55x |
| 7 | XAUT/USD | 34.438 | 3660 | -0.12% | 2.97x |
| 8 | FIGHT/USD | 33.534 | 0.04195 | +0.24% | 1.11x |
| 9 | CAP/USD | 32.462 | 0.128853 | +0.26% | 6.21x |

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

- Persisted scans: 4184; predictions: 40191; observations: 2531114.
- Matured sampled outcomes across 1/6/24/48h: 119944; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49436454080 · **Generation:** 4184 · **Legacy run:** 49436454080
**Main quote time:** 2026-12-15T01:17:25.446149+00:00 · **Legacy report time:** 2026-12-15T01:17:46.808902+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.74795 | 53.87 | +0.12% | 0.68x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD | 1390.13 | 52.95 | +0.16% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 3 | XAUT/USD | 3660 | 48.82 | -0.12% | 2.97x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD ⭐ | 0.128853 | 48.77 | +0.26% | 6.21x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 5 | LTC/USD | 39.75 | 48.73 | -0.28% | 0.52x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | MON/USD | 0.0074 | 44.53 | +0.54% | 0.50x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | USELESS/USD | 0.078 | 43.30 | -0.26% | 0.79x | WEAK 17/100 | EXTREME 85/100 | Do nothing |
| 8 | ALGO/USD | 0.09164 | 40.10 | -0.17% | 0.55x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | FIGHT/USD ⭐ | 0.04195 | 35.87 | +0.24% | 1.11x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.128913 | 51.11 | +0.26% | 6.21x | 9999 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD ⭐ | 0.04195 | 48.71 | +0.24% | 1.11x | 2577 | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CAP/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
