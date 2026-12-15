# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:38:35.742990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49480416088
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d030d295a664b30b6693e3013cf4a9d1f10e764 (atomic ledger/results publication)
**Ledger generation:** 4217 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00785 | 92.424 | 73.867 | +7.98% | +2.08% | 1.81x | 25.4 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 114.6 | 79.051 | 62.220 | +3.07% | +0.37% | 3.86x | 7.0 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.09274 | 67.450 | 54.272 | +1.91% | -0.36% | 8.03x | 7.6 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FHE/USD | 0.02018 | 52.903 | 56.676 | +11.06% | -0.35% | 0.80x | 39.5 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.128967 | 52.589 | 37.597 | +0.42% | -0.00% | 3.40x | 6.1 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MANTRA/USD | 0.001577 | 52.391 | 43.580 | +4.85% | +2.92% | 0.42x | 44.6 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 41/100 | EXTREME 97/100 | Do nothing | WATCH |
| 7 | INJ/USD | 4.721 | 48.559 | 51.517 | +2.12% | -0.61% | 1.01x | 8.5 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5443 | 46.592 | 36.498 | +0.57% | +0.48% | 1.77x | 3.7 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1003 | 33.355 | 39.153 | +0.80% | +0.00% | 0.42x | 20.0 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3676.6 | 29.039 | 38.570 | +0.81% | +0.03% | 0.03x | 0.3 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | TRUST/USD | 0.08188 | 12.739 | 27.586 | +0.69% | -1.27% | 0.15x | 19.6 | 2026-12-15T06:38:29.176138+00:00 | Not calibrated | WEAK 6/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.867 | 0.00785 | +2.08% | 1.81x |
| 2 | QNT/USD | 62.220 | 114.6 | +0.37% | 3.86x |
| 3 | FHE/USD | 56.676 | 0.02018 | -0.35% | 0.80x |
| 4 | ALGO/USD | 54.272 | 0.09274 | -0.36% | 8.03x |
| 5 | INJ/USD | 51.517 | 4.721 | -0.61% | 1.01x |
| 6 | MANTRA/USD | 43.580 | 0.001577 | +2.92% | 0.42x |
| 7 | ENA/USD | 39.153 | 0.1003 | +0.00% | 0.42x |
| 8 | XAUT/USD | 38.570 | 3676.6 | +0.03% | 0.03x |
| 9 | CAP/USD | 37.597 | 0.128967 | -0.00% | 3.40x |
| 10 | DOT/USD | 36.498 | 0.5443 | +0.48% | 1.77x |
| 11 | TRUST/USD | 27.586 | 0.08188 | -1.27% | 0.15x |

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

- Persisted scans: 4217; predictions: 40533; observations: 2550980.
- Matured sampled outcomes across 1/6/24/48h: 121001; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49480416088 · **Generation:** 4217 · **Legacy run:** 49480416088
**Main quote time:** 2026-12-15T06:38:35.742990+00:00 · **Legacy report time:** 2026-12-15T06:39:02.870597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00785 | 92.42 | +2.08% | 1.81x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 114.6 | 79.05 | +0.37% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.09274 | 67.45 | -0.36% | 8.03x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | FHE/USD | 0.02018 | 52.90 | -0.35% | 0.80x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 5 | CAP/USD | 0.128967 | 52.59 | -0.00% | 3.40x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | MANTRA/USD | 0.001577 | 52.39 | +2.92% | 0.42x | WEAK 41/100 | EXTREME 97/100 | Do nothing |
| 7 | INJ/USD | 4.721 | 48.56 | -0.61% | 1.01x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | DOT/USD ⭐ | 0.5443 | 46.59 | +0.48% | 1.77x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 9 | ENA/USD | 0.1003 | 33.35 | +0.00% | 0.42x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XAUT/USD | 3676.6 | 29.04 | +0.03% | 0.03x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 11 | TRUST/USD | 0.08188 | 12.74 | -1.27% | 0.15x | WEAK 6/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00789 | 86.51 | +2.08% | 1.81x | 7402 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 114.39 | 74.18 | +0.37% | 3.86x | 6351 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD ⭐ | 0.5448 | 48.42 | +0.48% | 1.77x | 10069 | STRONG 79/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** MON/USD, QNT/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
