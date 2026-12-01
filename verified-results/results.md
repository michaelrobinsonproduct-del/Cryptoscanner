# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:12:23.110666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46699822084
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e63effef7cb1fec61b7a4c2e62aef8632bc524fa (atomic ledger/results publication)
**Ledger generation:** 2614 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2684 | 96.564 | 82.062 | +4.17% | +0.51% | 2.19x | 4.3 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.0029 | 88.211 | 75.784 | +3.46% | -0.51% | 4.73x | 6.9 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BILL/USD | 0.004449 | 84.242 | 67.889 | +7.88% | +0.27% | 3.48x | 15.8 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | VVV/USD | 24.981 | 83.606 | 69.625 | +2.49% | -0.20% | 7.62x | 0.8 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SKY/USD | 0.05266 | 72.614 | 73.120 | +5.68% | +0.49% | 0.70x | 5.7 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.7026 | 70.863 | 51.810 | +2.48% | +0.81% | 14.34x | 0.6 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 60792.8 | 69.175 | 69.745 | +2.11% | +0.02% | 0.93x | 0.0 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1079 | 69.166 | 68.424 | +3.95% | -0.09% | 1.12x | 18.5 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | SUI/USD | 0.681 | 67.875 | 65.874 | +1.76% | +0.04% | 1.18x | 2.9 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95254 | 66.992 | 62.862 | +1.13% | -0.02% | 1.42x | 0.1 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07824 | 66.083 | 65.040 | +11.71% | +0.66% | 0.78x | 24.3 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | SOL/USD | 73.34 | 65.245 | 62.526 | +1.17% | -0.10% | 1.32x | 1.4 | 2026-12-01T17:12:14.819353+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 82.062 | 3.2684 | +0.51% | 2.19x |
| 2 | PUMP/USD | 75.784 | 0.0029 | -0.51% | 4.73x |
| 3 | SKY/USD | 73.120 | 0.05266 | +0.49% | 0.70x |
| 4 | XBT/USD | 69.745 | 60792.8 | +0.02% | 0.93x |
| 5 | VVV/USD | 69.625 | 24.981 | -0.20% | 7.62x |
| 6 | ENA/USD | 68.424 | 0.1079 | -0.09% | 1.12x |
| 7 | BILL/USD | 67.889 | 0.004449 | +0.27% | 3.48x |
| 8 | SUI/USD | 65.874 | 0.681 | +0.04% | 1.18x |
| 9 | SYRUP/USD | 65.040 | 0.07824 | +0.66% | 0.78x |
| 10 | XRP/USD | 62.862 | 0.95254 | -0.02% | 1.42x |
| 11 | SOL/USD | 62.526 | 73.34 | -0.10% | 1.32x |
| 12 | PEARL/USD | 51.810 | 1.7026 | +0.81% | 14.34x |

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

- Persisted scans: 2614; predictions: 23564; observations: 1584490.
- Matured sampled outcomes across 1/6/24/48h: 62783; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 205 (sampled only; not a success-rate estimate).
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

**Writer:** 46699822084 · **Generation:** 2614 · **Legacy run:** 46699822084
**Main quote time:** 2026-12-01T17:12:23.110666+00:00 · **Legacy report time:** 2026-12-01T17:13:09.726391+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2684 | 96.56 | +0.51% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.0029 | 88.21 | -0.51% | 4.73x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | BILL/USD | 0.004449 | 84.24 | +0.27% | 3.48x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 4 | VVV/USD | 24.981 | 83.61 | -0.20% | 7.62x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | SKY/USD | 0.05266 | 72.61 | +0.49% | 0.70x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 6 | PEARL/USD | 1.7026 | 70.86 | +0.81% | 14.34x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 7 | XBT/USD | 60792.8 | 69.17 | +0.02% | 0.93x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | ENA/USD | 0.1079 | 69.17 | -0.09% | 1.12x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 9 | SUI/USD | 0.681 | 67.88 | +0.04% | 1.18x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.95254 | 66.99 | -0.02% | 1.42x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | SYRUP/USD | 0.07824 | 66.08 | +0.66% | 0.78x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 12 | SOL/USD | 73.34 | 65.25 | -0.10% | 1.32x | MODERATE 53/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2708 | 91.64 | +0.51% | 2.19x | 18838 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
