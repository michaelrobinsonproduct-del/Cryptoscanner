# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T12:17:59.764957+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50292275743
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 66bd4fcd83b8bd4b3077671dd72cb662d0efc401 (atomic ledger/results publication)
**Ledger generation:** 4585 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.097307 | 105.020 | 78.739 | +6.03% | +2.81% | 2.22x | 19.6 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 26.923 | 88.401 | 65.131 | +3.21% | +1.65% | 6.45x | 8.2 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5614 | 74.356 | 58.374 | +0.61% | +0.20% | 4.42x | 1.8 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.78 | 72.809 | 68.438 | +2.03% | -0.13% | 1.50x | 1.6 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10433 | 70.748 | 66.735 | +2.22% | +0.07% | 1.37x | 7.7 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.0762 | 69.994 | 68.195 | +4.11% | -0.03% | 1.19x | 1.3 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0458775 | 59.422 | 55.687 | +0.55% | +0.17% | 1.29x | 1.5 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1440.2 | 56.826 | 57.291 | +0.33% | +0.06% | 0.92x | 0.1 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.3045 | 55.878 | 62.216 | +8.47% | -0.28% | 0.50x | 34.4 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | PUMP/USD | 0.002618 | 55.729 | 62.130 | +3.89% | +0.15% | 0.28x | 7.6 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.5539 | 54.832 | 61.910 | +1.41% | -0.15% | 0.37x | 2.2 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.2489 | 51.934 | 59.662 | +0.86% | +0.27% | 0.09x | 2.7 | 2026-12-18T12:17:50.872735+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 78.739 | 0.097307 | +2.81% | 2.22x |
| 2 | HYPE/USD | 68.438 | 63.78 | -0.13% | 1.50x |
| 3 | CC/USD | 68.195 | 0.0762 | -0.03% | 1.19x |
| 4 | ALGO/USD | 66.735 | 0.10433 | +0.07% | 1.37x |
| 5 | VVV/USD | 65.131 | 26.923 | +1.65% | 6.45x |
| 6 | PIEVERSE/USD | 62.216 | 4.3045 | -0.28% | 0.50x |
| 7 | PUMP/USD | 62.130 | 0.002618 | +0.15% | 0.28x |
| 8 | LINK/USD | 61.910 | 7.5539 | -0.15% | 0.37x |
| 9 | NEAR/USD | 59.662 | 2.2489 | +0.27% | 0.09x |
| 10 | SUI/USD | 58.374 | 0.5614 | +0.20% | 4.42x |
| 11 | ETH/USD | 57.291 | 1440.2 | +0.06% | 0.92x |
| 12 | XDG/USD | 55.687 | 0.0458775 | +0.17% | 1.29x |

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

- Persisted scans: 4585; predictions: 44889; observations: 2770923.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41015. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50292275743 · **Generation:** 4585 · **Legacy run:** 50292275743
**Main quote time:** 2026-12-18T12:17:59.764957+00:00 · **Legacy report time:** 2026-12-18T12:18:26.720090+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.097307 | 105.02 | +2.81% | 2.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 26.923 | 88.40 | +1.65% | 6.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5614 | 74.36 | +0.20% | 4.42x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 63.78 | 72.81 | -0.13% | 1.50x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.10433 | 70.75 | +0.07% | 1.37x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.0762 | 69.99 | -0.03% | 1.19x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0458775 | 59.42 | +0.17% | 1.29x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1440.2 | 56.83 | +0.06% | 0.92x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | PIEVERSE/USD | 4.3045 | 55.88 | -0.28% | 0.50x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | PUMP/USD | 0.002618 | 55.73 | +0.15% | 0.28x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.5539 | 54.83 | -0.15% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.2489 | 51.93 | +0.27% | 0.09x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.097353 | 92.71 | +2.81% | 2.22x | 20244 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 26.915 | 85.51 | +1.65% | 6.45x | 7443 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5614 | 64.34 | +0.20% | 4.42x | 7858 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10423 | 64.19 | +0.07% | 1.37x | 12174 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CAP/USD, VVV/USD, SUI/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
