# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T18:07:59.270868+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50354540949
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce5a3550bdd45a41e113b1d459bda9dc5b4f8669 (atomic ledger/results publication)
**Ledger generation:** 4607 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5833 | 101.052 | 85.881 | +4.53% | +0.03% | 2.79x | 1.7 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00879 | 89.691 | 91.721 | +10.29% | +0.57% | 0.51x | 11.4 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | VVV/USD | 27.807 | 89.371 | 95.848 | +6.60% | +0.28% | 0.21x | 8.3 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3444 | 87.418 | 87.346 | +5.14% | +0.58% | 0.72x | 7.3 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0471927 | 87.249 | 74.439 | +3.44% | +0.11% | 2.23x | 3.9 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002717 | 84.944 | 78.674 | +7.82% | +0.41% | 1.42x | 7.4 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1499.47 | 84.160 | 85.896 | +4.46% | +0.14% | 0.76x | 0.7 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.2 | 81.327 | 84.356 | +4.30% | +0.38% | 0.50x | 1.5 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10575 | 76.643 | 76.045 | +3.62% | +1.08% | 0.52x | 8.5 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 57.46 | 73.379 | 71.995 | +2.55% | +0.17% | 1.05x | 1.7 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.816e-06 | 71.707 | 56.444 | +1.76% | +0.05% | 4.21x | 2.6 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LINK/USD | 7.72433 | 71.299 | 78.545 | +3.69% | +0.26% | 0.14x | 4.6 | 2026-12-18T18:07:50.427578+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.848 | 27.807 | +0.28% | 0.21x |
| 2 | MON/USD | 91.721 | 0.00879 | +0.57% | 0.51x |
| 3 | NEAR/USD | 87.346 | 2.3444 | +0.58% | 0.72x |
| 4 | ETH/USD | 85.896 | 1499.47 | +0.14% | 0.76x |
| 5 | SUI/USD | 85.881 | 0.5833 | +0.03% | 2.79x |
| 6 | HYPE/USD | 84.356 | 65.2 | +0.38% | 0.50x |
| 7 | PUMP/USD | 78.674 | 0.002717 | +0.41% | 1.42x |
| 8 | LINK/USD | 78.545 | 7.72433 | +0.26% | 0.14x |
| 9 | ALGO/USD | 76.045 | 0.10575 | +1.08% | 0.52x |
| 10 | XDG/USD | 74.439 | 0.0471927 | +0.11% | 2.23x |
| 11 | SOL/USD | 71.995 | 57.46 | +0.17% | 1.05x |
| 12 | PEPE/USD | 56.444 | 3.816e-06 | +0.05% | 4.21x |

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

- Persisted scans: 4607; predictions: 45148; observations: 2784153.
- Matured sampled outcomes across 1/6/24/48h: 134688; gap abstentions: 41969. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50354540949 · **Generation:** 4607 · **Legacy run:** 50354540949
**Main quote time:** 2026-12-18T18:07:59.270868+00:00 · **Legacy report time:** 2026-12-18T18:08:28.416932+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5833 | 101.05 | +0.03% | 2.79x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00879 | 89.69 | +0.57% | 0.51x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 3 | VVV/USD | 27.807 | 89.37 | +0.28% | 0.21x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD | 2.3444 | 87.42 | +0.58% | 0.72x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0471927 | 87.25 | +0.11% | 2.23x | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.002717 | 84.94 | +0.41% | 1.42x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1499.47 | 84.16 | +0.14% | 0.76x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 65.2 | 81.33 | +0.38% | 0.50x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 9 | ALGO/USD | 0.10575 | 76.64 | +1.08% | 0.52x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD ⭐ | 57.46 | 73.38 | +0.17% | 1.05x | STRONG 72/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.816e-06 | 71.71 | +0.05% | 4.21x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | LINK/USD | 7.72433 | 71.30 | +0.26% | 0.14x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0471513 | 90.31 | +0.11% | 2.23x | 7922 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | INJ/USD | 4.913 | 83.61 | +0.70% | 1.89x | 3705 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 57.4 | 78.58 | +0.17% | 1.05x | 38320 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
