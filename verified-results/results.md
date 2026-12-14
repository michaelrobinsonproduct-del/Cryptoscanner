# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:31:52.477348+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49322320094
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28044815d4132edd90336d6faa173623898261f8 (atomic ledger/results publication)
**Ledger generation:** 4126 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8035 | 88.868 | 68.698 | +9.66% | +1.03% | 4.08x | 21.2 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | TAO/USD | 157.0418 | 85.631 | 92.496 | +5.91% | -1.14% | 0.88x | 7.8 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | MON/USD | 0.00741 | 82.515 | 78.084 | +9.62% | +0.54% | 1.17x | 13.5 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 57.75 | 73.663 | 58.034 | +0.56% | +0.16% | 2.48x | 1.7 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDC/USD | 0.0248 | 64.661 | 53.511 | +3.64% | -0.08% | 2.16x | 8.1 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.49 | 64.456 | 64.446 | +1.69% | +0.06% | 0.97x | 4.8 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 7 | OP/USD | 0.0633 | 62.835 | 46.407 | +2.91% | +0.29% | 2.93x | 9.5 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 8 | UNI/USD | 4.0024 | 56.556 | 45.011 | +1.18% | -0.69% | 3.03x | 5.8 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5792 | 55.116 | 42.541 | +0.35% | +0.09% | 2.21x | 1.7 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.36387 | 54.014 | 53.712 | +4.07% | -0.37% | 1.22x | 11.7 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.24021 | 45.938 | 38.764 | +0.45% | -0.06% | 1.75x | 6.8 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TRX/USD | 0.278453 | 44.899 | 40.991 | +0.82% | -0.02% | 1.40x | 2.2 | 2026-12-14T15:31:44.204312+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 92.496 | 157.0418 | -1.14% | 0.88x |
| 2 | MON/USD | 78.084 | 0.00741 | +0.54% | 1.17x |
| 3 | TRUMP/USD | 68.698 | 0.8035 | +1.03% | 4.08x |
| 4 | HYPE/USD | 64.446 | 62.49 | +0.06% | 0.97x |
| 5 | SOL/USD | 58.034 | 57.75 | +0.16% | 2.48x |
| 6 | MORPHO/USD | 53.712 | 1.36387 | -0.37% | 1.22x |
| 7 | XDC/USD | 53.511 | 0.0248 | -0.08% | 2.16x |
| 8 | OP/USD | 46.407 | 0.0633 | +0.29% | 2.93x |
| 9 | UNI/USD | 45.011 | 4.0024 | -0.69% | 3.03x |
| 10 | SUI/USD | 42.541 | 0.5792 | +0.09% | 2.21x |
| 11 | TRX/USD | 40.991 | 0.278453 | -0.02% | 1.40x |
| 12 | LINK/USD | 38.764 | 7.24021 | -0.06% | 1.75x |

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

- Persisted scans: 4126; predictions: 39684; observations: 2496207.
- Matured sampled outcomes across 1/6/24/48h: 117759; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49322320094 · **Generation:** 4126 · **Legacy run:** 49322320094
**Main quote time:** 2026-12-14T15:31:52.477348+00:00 · **Legacy report time:** 2026-12-14T15:32:32.318228+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8035 | 88.87 | +1.03% | 4.08x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 2 | TAO/USD | 157.0418 | 85.63 | -1.14% | 0.88x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 3 | MON/USD ⭐ | 0.00741 | 82.51 | +0.54% | 1.17x | STRONG 81/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD ⭐ | 57.75 | 73.66 | +0.16% | 2.48x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | XDC/USD | 0.0248 | 64.66 | -0.08% | 2.16x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 6 | HYPE/USD | 62.49 | 64.46 | +0.06% | 0.97x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 7 | OP/USD | 0.0633 | 62.84 | +0.29% | 2.93x | STRONG 86/100 | HIGH 67/100 | Watch |
| 8 | UNI/USD | 4.0024 | 56.56 | -0.69% | 3.03x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.5792 | 55.12 | +0.09% | 2.21x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | MORPHO/USD | 1.36387 | 54.01 | -0.37% | 1.22x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 11 | LINK/USD | 7.24021 | 45.94 | -0.06% | 1.75x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | TRX/USD | 0.278453 | 44.90 | -0.02% | 1.40x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.802 | 83.68 | +1.03% | 4.08x | 3233 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00745 | 78.24 | +0.54% | 1.17x | 5633 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | SOL/USD ⭐ | 57.76 | 61.84 | +0.16% | 2.48x | 26497 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUMP/USD, MON/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
