# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:51:45.918388+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49301380359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1f0536be208acfc576c48d74aa4a8c9ac4daa3ef (atomic ledger/results publication)
**Ledger generation:** 4116 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.1397 | 116.812 | 96.095 | +6.66% | +1.14% | 3.86x | 4.9 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.41 | 69.086 | 65.135 | +1.56% | -0.18% | 1.48x | 1.6 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8036 | 63.876 | 70.778 | +9.68% | -0.38% | 0.50x | 16.2 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00741 | 63.027 | 70.773 | +9.62% | +0.00% | 0.23x | 27.0 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5648 | 62.645 | 42.548 | +1.53% | +1.02% | 4.49x | 1.8 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SOL/USD | 57.59 | 54.233 | 56.082 | +0.28% | +0.07% | 0.78x | 1.7 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 7 | WLFI/USD | 0.00676 | 47.754 | 60.458 | +6.29% | -0.88% | 0.17x | 29.7 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.0278 | 46.230 | 49.075 | +1.82% | +0.17% | 0.63x | 5.0 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | STRK/USD | 0.03864 | 44.415 | 33.507 | +0.60% | -0.82% | 4.00x | 18.1 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 10 | TRX/USD | 0.278098 | 43.486 | 39.438 | +0.69% | +0.14% | 1.34x | 1.7 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5804 | 43.340 | 42.224 | +0.55% | +0.05% | 1.09x | 1.7 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.124116 | 32.747 | 40.272 | +0.35% | +0.09% | 0.20x | 5.2 | 2026-12-14T13:51:38.014519+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.095 | 158.1397 | +1.14% | 3.86x |
| 2 | TRUMP/USD | 70.778 | 0.8036 | -0.38% | 0.50x |
| 3 | MON/USD | 70.773 | 0.00741 | +0.00% | 0.23x |
| 4 | HYPE/USD | 65.135 | 62.41 | -0.18% | 1.48x |
| 5 | WLFI/USD | 60.458 | 0.00676 | -0.88% | 0.17x |
| 6 | SOL/USD | 56.082 | 57.59 | +0.07% | 0.78x |
| 7 | UNI/USD | 49.075 | 4.0278 | +0.17% | 0.63x |
| 8 | DOT/USD | 42.548 | 0.5648 | +1.02% | 4.49x |
| 9 | SUI/USD | 42.224 | 0.5804 | +0.05% | 1.09x |
| 10 | ADA/USD | 40.272 | 0.124116 | +0.09% | 0.20x |
| 11 | TRX/USD | 39.438 | 0.278098 | +0.14% | 1.34x |
| 12 | STRK/USD | 33.507 | 0.03864 | -0.82% | 4.00x |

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

- Persisted scans: 4116; predictions: 39565; observations: 2490188.
- Matured sampled outcomes across 1/6/24/48h: 117403; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49301380359 · **Generation:** 4116 · **Legacy run:** 49301380359
**Main quote time:** 2026-12-14T13:51:45.918388+00:00 · **Legacy report time:** 2026-12-14T13:52:24.933171+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.1397 | 116.81 | +1.14% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 62.41 | 69.09 | -0.18% | 1.48x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | TRUMP/USD | 0.8036 | 63.88 | -0.38% | 0.50x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 4 | MON/USD | 0.00741 | 63.03 | +0.00% | 0.23x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 5 | DOT/USD | 0.5648 | 62.65 | +1.02% | 4.49x | STRONG 86/100 | HIGH 60/100 | Watch |
| 6 | SOL/USD | 57.59 | 54.23 | +0.07% | 0.78x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 7 | WLFI/USD | 0.00676 | 47.75 | -0.88% | 0.17x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 8 | UNI/USD | 4.0278 | 46.23 | +0.17% | 0.63x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 9 | STRK/USD | 0.03864 | 44.41 | -0.82% | 4.00x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 10 | TRX/USD | 0.278098 | 43.49 | +0.14% | 1.34x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 11 | SUI/USD | 0.5804 | 43.34 | +0.05% | 1.09x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.124116 | 32.75 | +0.09% | 0.20x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.4709 | 95.58 | +1.14% | 3.86x | 6907 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
