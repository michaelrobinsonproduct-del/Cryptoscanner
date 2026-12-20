# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T19:37:36.310120+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50669789457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e125005b255a07a7e54f99e2fabcf6b867a6b14a (atomic ledger/results publication)
**Ledger generation:** 4811 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.352 | 99.631 | 93.295 | +9.72% | -0.28% | 1.77x | 13.4 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11251 | 91.698 | 85.750 | +7.69% | -1.81% | 4.18x | 12.4 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 3.8922 | 85.184 | 72.358 | +8.25% | -0.43% | 6.96x | 13.1 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.17 | 76.192 | 60.669 | +1.02% | +0.10% | 9.76x | 3.0 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 383.87 | 72.720 | 57.069 | +0.93% | +0.13% | 7.66x | 8.9 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04077 | 68.774 | 72.893 | +4.51% | +0.12% | 0.53x | 2.5 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PROS/USD | 0.6632 | 66.671 | 68.479 | +10.46% | +0.81% | 0.42x | 18.1 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5186 | 53.772 | 54.698 | +3.84% | -0.07% | 0.94x | 12.5 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | LUNA/USD | 3.899e-05 | 51.443 | 51.281 | +3.61% | -0.79% | 1.41x | 10.3 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | LTC/USD | 44.1 | 51.437 | 52.784 | +0.64% | -0.25% | 0.99x | 4.5 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | VET/USD | 0.004588 | 48.514 | 34.385 | +0.57% | -0.17% | 25.44x | 4.4 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PONS/USD | 0.157 | 32.841 | 40.294 | +2.08% | -0.57% | 0.54x | 12.8 | 2026-12-20T19:37:30.104741+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.295 | 31.352 | -0.28% | 1.77x |
| 2 | ALGO/USD | 85.750 | 0.11251 | -1.81% | 4.18x |
| 3 | NIGHT/USD | 72.893 | 0.04077 | +0.12% | 0.53x |
| 4 | PIEVERSE/USD | 72.358 | 3.8922 | -0.43% | 6.96x |
| 5 | PROS/USD | 68.479 | 0.6632 | +0.81% | 0.42x |
| 6 | HYPE/USD | 60.669 | 67.17 | +0.10% | 9.76x |
| 7 | XMR/USD | 57.069 | 383.87 | +0.13% | 7.66x |
| 8 | PEARL/USD | 54.698 | 1.5186 | -0.07% | 0.94x |
| 9 | LTC/USD | 52.784 | 44.1 | -0.25% | 0.99x |
| 10 | LUNA/USD | 51.281 | 3.899e-05 | -0.79% | 1.41x |
| 11 | PONS/USD | 40.294 | 0.157 | -0.57% | 0.54x |
| 12 | VET/USD | 34.385 | 0.004588 | -0.17% | 25.44x |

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

- Persisted scans: 4811; predictions: 47325; observations: 2906979.
- Matured sampled outcomes across 1/6/24/48h: 139779; gap abstentions: 46014. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50669789457 · **Generation:** 4811 · **Legacy run:** 50669789457
**Main quote time:** 2026-12-20T19:37:36.310120+00:00 · **Legacy report time:** 2026-12-20T19:38:18.869551+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.352 | 99.63 | -0.28% | 1.77x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.11251 | 91.70 | -1.81% | 4.18x | STRONG 71/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | PIEVERSE/USD | 3.8922 | 85.18 | -0.43% | 6.96x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD ⭐ | 67.17 | 76.19 | +0.10% | 9.76x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 383.87 | 72.72 | +0.13% | 7.66x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.04077 | 68.77 | +0.12% | 0.53x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | PROS/USD | 0.6632 | 66.67 | +0.81% | 0.42x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 8 | PEARL/USD | 1.5186 | 53.77 | -0.07% | 0.94x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | LUNA/USD | 3.899e-05 | 51.44 | -0.79% | 1.41x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 10 | LTC/USD | 44.1 | 51.44 | -0.25% | 0.99x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | VET/USD | 0.004588 | 48.51 | -0.17% | 25.44x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | PONS/USD | 0.157 | 32.84 | -0.57% | 0.54x | WEAK 16/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.21 | 70.33 | +0.10% | 9.76x | 8050 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 384.04 | 57.06 | +0.13% | 7.66x | 10953 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
