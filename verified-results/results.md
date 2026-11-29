# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:58:35.936220+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46222442312
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9dd76a89f9e3fc82cc87ed3bd2c87b76ea63802a (atomic ledger/results publication)
**Ledger generation:** 2248 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05621 | 90.740 | 99.111 | +6.74% | -0.11% | 0.22x | 1.8 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LINK/USD | 9.10618 | 60.251 | 45.118 | +0.73% | +0.03% | 2.56x | 3.5 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 723.47 | 48.703 | 57.675 | +0.59% | -0.20% | 0.20x | 2.9 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | TEL/USD | 0.00233 | 43.902 | 32.039 | +1.35% | +0.30% | 2.04x | 17.2 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.758 | 43.105 | 37.194 | +0.40% | -0.26% | 1.72x | 13.2 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FUN/USD | 0.01042 | 39.014 | 47.771 | +3.07% | -0.48% | 0.36x | 9.6 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1357 | 34.235 | 30.027 | +0.30% | +0.22% | 1.31x | 7.4 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002562 | 30.657 | 30.476 | +0.91% | -0.16% | 1.10x | 15.6 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | GALA/USD | 0.001374 | 20.725 | 22.327 | +0.37% | +0.37% | 0.66x | 22.0 | 2026-11-29T03:58:29.807840+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 99.111 | 0.05621 | -0.11% | 0.22x |
| 2 | ZEC/USD | 57.675 | 723.47 | -0.20% | 0.20x |
| 3 | FUN/USD | 47.771 | 0.01042 | -0.48% | 0.36x |
| 4 | LINK/USD | 45.118 | 9.10618 | +0.03% | 2.56x |
| 5 | TRUMP/USD | 37.194 | 0.758 | -0.26% | 1.72x |
| 6 | TEL/USD | 32.039 | 0.00233 | +0.30% | 2.04x |
| 7 | PUMP/USD | 30.476 | 0.002562 | -0.16% | 1.10x |
| 8 | WIF/USD | 30.027 | 0.1357 | +0.22% | 1.31x |
| 9 | GALA/USD | 22.327 | 0.001374 | +0.37% | 0.66x |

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

- Persisted scans: 2248; predictions: 19762; observations: 1361452.
- Matured sampled outcomes across 1/6/24/48h: 49112; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46222442312 · **Generation:** 2248 · **Legacy run:** 46222442312
**Main quote time:** 2026-11-29T03:58:35.936220+00:00 · **Legacy report time:** 2026-11-29T03:59:38.134676+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05621 | 90.74 | -0.11% | 0.22x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | LINK/USD | 9.10618 | 60.25 | +0.03% | 2.56x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 723.47 | 48.70 | -0.20% | 0.20x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | TEL/USD ⭐ | 0.00233 | 43.90 | +0.30% | 2.04x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 5 | TRUMP/USD | 0.758 | 43.10 | -0.26% | 1.72x | WEAK 37/100 | HIGH 67/100 | Watch |
| 6 | FUN/USD | 0.01042 | 39.01 | -0.48% | 0.36x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 7 | WIF/USD | 0.1357 | 34.24 | +0.22% | 1.31x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 8 | PUMP/USD | 0.002562 | 30.66 | -0.16% | 1.10x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | GALA/USD | 0.001374 | 20.73 | +0.37% | 0.66x | WEAK 30/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TEL/USD ⭐ | 0.00233 | 43.20 | +0.30% | 2.04x | 2550 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TEL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
