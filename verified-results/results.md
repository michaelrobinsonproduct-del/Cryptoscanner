# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T01:28:19.702879+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47011295134
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6ef615105cabed230146c510be23edd60fff9abe (atomic ledger/results publication)
**Ledger generation:** 2800 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00914 | 70.490 | 48.308 | +0.99% | +1.44% | 8.26x | 11.0 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0579129 | 61.649 | 46.144 | +0.32% | +0.10% | 9.55x | 1.1 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1660.63 | 59.127 | 61.462 | +0.93% | +0.06% | 0.74x | 0.1 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | APE/USD | 0.05852 | 57.845 | 56.489 | +4.31% | +1.38% | 0.45x | 18.8 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | SOL/USD | 71.09 | 54.073 | 60.355 | +0.87% | +0.14% | 0.30x | 1.4 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 59303.8 | 53.270 | 60.199 | +0.74% | +0.12% | 0.25x | 0.0 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XMR/USD | 389.6 | 53.150 | 55.022 | +0.26% | +0.34% | 0.64x | 3.6 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.93002 | 51.004 | 57.205 | +0.40% | +0.02% | 0.37x | 1.2 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 8.88866 | 48.614 | 45.011 | +0.50% | +0.21% | 1.26x | 3.2 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6611 | 44.772 | 50.699 | +0.44% | -0.17% | 0.49x | 3.0 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | QNT/USD | 142.57 | 37.299 | 42.962 | +0.48% | +0.05% | 0.41x | 4.2 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.796 | 35.343 | 44.052 | +1.34% | -0.08% | 0.17x | 5.2 | 2026-12-03T01:28:11.756608+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 61.462 | 1660.63 | +0.06% | 0.74x |
| 2 | SOL/USD | 60.355 | 71.09 | +0.14% | 0.30x |
| 3 | XBT/USD | 60.199 | 59303.8 | +0.12% | 0.25x |
| 4 | XRP/USD | 57.205 | 0.93002 | +0.02% | 0.37x |
| 5 | APE/USD | 56.489 | 0.05852 | +1.38% | 0.45x |
| 6 | XMR/USD | 55.022 | 389.6 | +0.34% | 0.64x |
| 7 | SUI/USD | 50.699 | 0.6611 | -0.17% | 0.49x |
| 8 | MON/USD | 48.308 | 0.00914 | +1.44% | 8.26x |
| 9 | XDG/USD | 46.144 | 0.0579129 | +0.10% | 9.55x |
| 10 | LINK/USD | 45.011 | 8.88866 | +0.21% | 1.26x |
| 11 | UNI/USD | 44.052 | 4.796 | -0.08% | 0.17x |
| 12 | QNT/USD | 42.962 | 142.57 | +0.05% | 0.41x |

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

- Persisted scans: 2800; predictions: 25641; observations: 1698089.
- Matured sampled outcomes across 1/6/24/48h: 71303; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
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

**Writer:** 47011295134 · **Generation:** 2800 · **Legacy run:** 47011295134
**Main quote time:** 2026-12-03T01:28:19.702879+00:00 · **Legacy report time:** 2026-12-03T01:29:10.143957+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00914 | 70.49 | +1.44% | 8.26x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0579129 | 61.65 | +0.10% | 9.55x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1660.63 | 59.13 | +0.06% | 0.74x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | APE/USD | 0.05852 | 57.84 | +1.38% | 0.45x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 5 | SOL/USD | 71.09 | 54.07 | +0.14% | 0.30x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 59303.8 | 53.27 | +0.12% | 0.25x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | XMR/USD | 389.6 | 53.15 | +0.34% | 0.64x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.93002 | 51.00 | +0.02% | 0.37x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD ⭐ | 8.88866 | 48.61 | +0.21% | 1.26x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.6611 | 44.77 | -0.17% | 0.49x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | QNT/USD | 142.57 | 37.30 | +0.05% | 0.41x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.796 | 35.34 | -0.08% | 0.17x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0579084 | 54.46 | +0.10% | 9.55x | 5603 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 8.88961 | 45.78 | +0.21% | 1.26x | 4553 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
