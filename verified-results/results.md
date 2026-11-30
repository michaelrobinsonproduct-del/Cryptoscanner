# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T17:34:57.264904+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46473907842
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d20fc0e914e9fd304183b31fed4e01a0025143e4 (atomic ledger/results publication)
**Ledger generation:** 2473 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0580637 | 74.789 | 60.636 | +1.09% | -0.17% | 56.09x | 4.0 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 774.06 | 65.719 | 75.050 | +3.15% | -0.38% | 0.26x | 4.0 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04928 | 61.926 | 68.251 | +5.19% | +0.24% | 0.25x | 8.1 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | XNY/USD | 0.004801 | 59.044 | 62.278 | +7.28% | +0.61% | 0.37x | 27.1 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | DOT/USD | 0.6418 | 54.718 | 42.816 | +1.76% | -0.62% | 4.56x | 4.7 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ME/USD | 0.03386 | 50.286 | 52.547 | +5.16% | -0.15% | 0.85x | 29.5 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 20/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.024618 | 48.008 | 50.064 | +3.19% | -0.51% | 1.05x | 6.1 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.976 | 47.857 | 58.677 | +0.74% | -0.35% | 0.10x | 3.0 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07479 | 37.413 | 36.308 | +0.59% | -0.05% | 1.14x | 5.4 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 6.42 | 37.331 | 45.303 | +0.53% | -0.08% | 0.24x | 4.7 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ICP/USD | 1.927 | 23.359 | 30.159 | +0.47% | -0.16% | 0.40x | 15.6 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | WLD/USD | 0.242 | 21.904 | 27.752 | +0.29% | -0.37% | 0.60x | 12.4 | 2026-11-30T17:34:49.340478+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.050 | 774.06 | -0.38% | 0.26x |
| 2 | SKY/USD | 68.251 | 0.04928 | +0.24% | 0.25x |
| 3 | XNY/USD | 62.278 | 0.004801 | +0.61% | 0.37x |
| 4 | XDG/USD | 60.636 | 0.0580637 | -0.17% | 56.09x |
| 5 | NEAR/USD | 58.677 | 2.976 | -0.35% | 0.10x |
| 6 | ME/USD | 52.547 | 0.03386 | -0.15% | 0.85x |
| 7 | SENT/USD | 50.064 | 0.024618 | -0.51% | 1.05x |
| 8 | AVAX/USD | 45.303 | 6.42 | -0.08% | 0.24x |
| 9 | DOT/USD | 42.816 | 0.6418 | -0.62% | 4.56x |
| 10 | CC/USD | 36.308 | 0.07479 | -0.05% | 1.14x |
| 11 | ICP/USD | 30.159 | 1.927 | -0.16% | 0.40x |
| 12 | WLD/USD | 27.752 | 0.242 | -0.37% | 0.60x |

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

- Persisted scans: 2473; predictions: 22018; observations: 1498478.
- Matured sampled outcomes across 1/6/24/48h: 57130; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46473907842 · **Generation:** 2473 · **Legacy run:** 46473907842
**Main quote time:** 2026-11-30T17:34:57.264904+00:00 · **Legacy report time:** 2026-11-30T17:36:02.813678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0580637 | 74.79 | -0.17% | 56.09x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 774.06 | 65.72 | -0.38% | 0.26x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 3 | SKY/USD | 0.04928 | 61.93 | +0.24% | 0.25x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 4 | XNY/USD | 0.004801 | 59.04 | +0.61% | 0.37x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 5 | DOT/USD | 0.6418 | 54.72 | -0.62% | 4.56x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 6 | ME/USD | 0.03386 | 50.29 | -0.15% | 0.85x | WEAK 20/100 | EXTREME 92/100 | Do nothing |
| 7 | SENT/USD | 0.024618 | 48.01 | -0.51% | 1.05x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | NEAR/USD | 2.976 | 47.86 | -0.35% | 0.10x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CC/USD | 0.07479 | 37.41 | -0.05% | 1.14x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | AVAX/USD | 6.42 | 37.33 | -0.08% | 0.24x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ICP/USD | 1.927 | 23.36 | -0.16% | 0.40x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 12 | WLD/USD | 0.242 | 21.90 | -0.37% | 0.60x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.005638 | 87.14 | +0.07% | 3.37x | 4484 | STRONG 89/100 | HIGH 60/100 | Watch |
| 2 | CAP/USD | 0.096001 | 81.10 | +0.58% | 12.45x | 5881 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 3 | 2Z/USD | 0.01794 | 69.09 | +0.28% | 1.72x | 1971 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
