# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T18:56:58.468382+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50364648652
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ecd1918c6632cd3d83ec499acb12e3a604ba9a2 (atomic ledger/results publication)
**Ledger generation:** 4611 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.407 | 101.111 | 85.526 | +5.06% | +0.12% | 3.38x | 9.8 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5878 | 90.287 | 91.533 | +5.34% | +0.34% | 0.70x | 1.7 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | MON/USD | 0.00859 | 90.096 | 89.755 | +7.78% | -1.15% | 1.61x | 11.6 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3361 | 88.665 | 86.658 | +4.77% | -0.21% | 1.31x | 3.4 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0475132 | 84.100 | 80.331 | +4.14% | +0.08% | 1.34x | 0.9 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1498.54 | 82.389 | 85.743 | +4.40% | -0.30% | 0.81x | 0.1 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.4 | 81.572 | 86.598 | +4.62% | +0.09% | 0.45x | 1.5 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.74549 | 78.940 | 81.328 | +3.98% | -0.20% | 0.86x | 3.0 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002735 | 77.989 | 76.906 | +8.53% | +0.22% | 1.00x | 11.0 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 57.75 | 75.588 | 75.623 | +3.07% | +0.03% | 0.98x | 1.7 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CC/USD | 0.07622 | 70.161 | 67.303 | +4.14% | +0.18% | 1.19x | 1.3 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 45719.9 | 68.401 | 69.768 | +2.11% | -0.25% | 0.99x | 0.0 | 2026-12-18T18:56:52.251075+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 91.533 | 0.5878 | +0.34% | 0.70x |
| 2 | MON/USD | 89.755 | 0.00859 | -1.15% | 1.61x |
| 3 | NEAR/USD | 86.658 | 2.3361 | -0.21% | 1.31x |
| 4 | HYPE/USD | 86.598 | 65.4 | +0.09% | 0.45x |
| 5 | ETH/USD | 85.743 | 1498.54 | -0.30% | 0.81x |
| 6 | VVV/USD | 85.526 | 27.407 | +0.12% | 3.38x |
| 7 | LINK/USD | 81.328 | 7.74549 | -0.20% | 0.86x |
| 8 | XDG/USD | 80.331 | 0.0475132 | +0.08% | 1.34x |
| 9 | PUMP/USD | 76.906 | 0.002735 | +0.22% | 1.00x |
| 10 | SOL/USD | 75.623 | 57.75 | +0.03% | 0.98x |
| 11 | XBT/USD | 69.768 | 45719.9 | -0.25% | 0.99x |
| 12 | CC/USD | 67.303 | 0.07622 | +0.18% | 1.19x |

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

- Persisted scans: 4611; predictions: 45196; observations: 2786561.
- Matured sampled outcomes across 1/6/24/48h: 134724; gap abstentions: 42062. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50364648652 · **Generation:** 4611 · **Legacy run:** 50364648652
**Main quote time:** 2026-12-18T18:56:58.468382+00:00 · **Legacy report time:** 2026-12-18T18:57:30.457302+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.407 | 101.11 | +0.12% | 3.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD | 0.5878 | 90.29 | +0.34% | 0.70x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | MON/USD | 0.00859 | 90.10 | -1.15% | 1.61x | MODERATE 60/100 | VERY_HIGH 71/100 | Watch |
| 4 | NEAR/USD | 2.3361 | 88.66 | -0.21% | 1.31x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0475132 | 84.10 | +0.08% | 1.34x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1498.54 | 82.39 | -0.30% | 0.81x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 65.4 | 81.57 | +0.09% | 0.45x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.74549 | 78.94 | -0.20% | 0.86x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | PUMP/USD | 0.002735 | 77.99 | +0.22% | 1.00x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 57.75 | 75.59 | +0.03% | 0.98x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | CC/USD ⭐ | 0.07622 | 70.16 | +0.18% | 1.19x | STRONG 70/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 45719.9 | 68.40 | -0.25% | 0.99x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0475195 | 99.46 | +0.08% | 1.34x | 7787 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 27.453 | 93.79 | +0.12% | 3.38x | 10483 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.07622 | 86.47 | +0.18% | 1.19x | 7219 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, XDG/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
