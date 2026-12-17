# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T02:14:44.748752+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49956859654
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f924c47eca986f51e8502b3a45939e490709a191 (atomic ledger/results publication)
**Ledger generation:** 4447 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.3 | 94.063 | 83.899 | +4.34% | +0.49% | 1.77x | 3.0 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 353.77 | 87.852 | 67.646 | +2.96% | +1.04% | 7.64x | 10.2 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 153.9913 | 78.869 | 65.106 | +1.83% | +0.47% | 2.14x | 5.5 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2856 | 78.525 | 61.242 | +1.20% | +0.46% | 4.46x | 4.4 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1388.19 | 71.478 | 70.099 | +2.16% | -0.12% | 1.20x | 0.1 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.761e-06 | 69.773 | 72.918 | +3.52% | -0.29% | 0.83x | 2.7 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74059 | 68.786 | 62.104 | +1.07% | -0.02% | 1.68x | 0.8 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 44825.1 | 67.172 | 68.425 | +1.92% | -0.40% | 1.07x | 0.0 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03382 | 65.228 | 69.299 | +4.03% | +0.09% | 0.55x | 11.8 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 55.12 | 63.487 | 66.632 | +1.79% | +0.15% | 0.61x | 1.8 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.12103 | 60.092 | 46.195 | +0.48% | -0.22% | 5.40x | 5.8 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9251 | 56.312 | 54.413 | +2.05% | +0.27% | 1.05x | 1.8 | 2026-12-17T02:14:36.535153+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 83.899 | 66.3 | +0.49% | 1.77x |
| 2 | PEPE/USD | 72.918 | 3.761e-06 | -0.29% | 0.83x |
| 3 | ETH/USD | 70.099 | 1388.19 | -0.12% | 1.20x |
| 4 | NIGHT/USD | 69.299 | 0.03382 | +0.09% | 0.55x |
| 5 | XBT/USD | 68.425 | 44825.1 | -0.40% | 1.07x |
| 6 | XMR/USD | 67.646 | 353.77 | +1.04% | 7.64x |
| 7 | SOL/USD | 66.632 | 55.12 | +0.15% | 0.61x |
| 8 | TAO/USD | 65.106 | 153.9913 | +0.47% | 2.14x |
| 9 | XRP/USD | 62.104 | 0.74059 | -0.02% | 1.68x |
| 10 | NEAR/USD | 61.242 | 2.2856 | +0.46% | 4.46x |
| 11 | UNI/USD | 54.413 | 3.9251 | +0.27% | 1.05x |
| 12 | ADA/USD | 46.195 | 0.12103 | -0.22% | 5.40x |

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

- Persisted scans: 4447; predictions: 43236; observations: 2688300.
- Matured sampled outcomes across 1/6/24/48h: 127301; gap abstentions: 40567. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49956859654 · **Generation:** 4447 · **Legacy run:** 49956859654
**Main quote time:** 2026-12-17T02:14:44.748752+00:00 · **Legacy report time:** 2026-12-17T02:15:10.977867+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.3 | 94.06 | +0.49% | 1.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 353.77 | 87.85 | +1.04% | 7.64x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | TAO/USD | 153.9913 | 78.87 | +0.47% | 2.14x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.2856 | 78.53 | +0.46% | 4.46x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD | 1388.19 | 71.48 | -0.12% | 1.20x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | PEPE/USD | 3.761e-06 | 69.77 | -0.29% | 0.83x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.74059 | 68.79 | -0.02% | 1.68x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 44825.1 | 67.17 | -0.40% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.03382 | 65.23 | +0.09% | 0.55x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 55.12 | 63.49 | +0.15% | 0.61x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.12103 | 60.09 | -0.22% | 5.40x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 3.9251 | 56.31 | +0.27% | 1.05x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.4 | 96.94 | +0.29% | 1.52x | 16272 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 354.75 | 85.87 | +1.21% | 6.61x | 9868 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | USELESS/USD | 0.08807 | 75.78 | +1.57% | 2.59x | 2414 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** HYPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
