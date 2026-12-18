# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T19:13:01.691496+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50367347658
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a30830dd4f5d19610be2b8a5fefb41008ac827e (atomic ledger/results publication)
**Ledger generation:** 4612 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3417 | 104.254 | 88.208 | +5.02% | +0.51% | 2.35x | 3.8 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 57.98 | 94.900 | 78.499 | +3.48% | +0.52% | 2.38x | 1.7 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 27.614 | 94.346 | 91.471 | +5.86% | +0.69% | 0.94x | 9.1 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 4 | MON/USD | 0.0086 | 92.393 | 89.419 | +7.90% | +0.23% | 1.18x | 11.6 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5884 | 90.319 | 91.437 | +5.45% | +0.34% | 0.72x | 3.4 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1500.85 | 87.406 | 85.836 | +4.56% | +0.35% | 0.98x | 2.1 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002754 | 84.979 | 78.869 | +9.29% | +0.84% | 1.19x | 7.3 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0475967 | 83.296 | 81.369 | +4.32% | +0.28% | 1.05x | 1.1 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.75351 | 82.122 | 82.005 | +4.08% | +0.19% | 0.92x | 3.2 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XMR/USD | 366.89 | 79.144 | 71.950 | +2.56% | +0.66% | 1.39x | 1.9 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.49 | 78.710 | 86.844 | +4.77% | +0.09% | 0.14x | 3.1 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AAVE/USD | 95.1 | 75.208 | 63.583 | +3.82% | -0.28% | 2.30x | 3.2 | 2026-12-18T19:12:52.889029+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.471 | 27.614 | +0.69% | 0.94x |
| 2 | SUI/USD | 91.437 | 0.5884 | +0.34% | 0.72x |
| 3 | MON/USD | 89.419 | 0.0086 | +0.23% | 1.18x |
| 4 | NEAR/USD | 88.208 | 2.3417 | +0.51% | 2.35x |
| 5 | HYPE/USD | 86.844 | 65.49 | +0.09% | 0.14x |
| 6 | ETH/USD | 85.836 | 1500.85 | +0.35% | 0.98x |
| 7 | LINK/USD | 82.005 | 7.75351 | +0.19% | 0.92x |
| 8 | XDG/USD | 81.369 | 0.0475967 | +0.28% | 1.05x |
| 9 | PUMP/USD | 78.869 | 0.002754 | +0.84% | 1.19x |
| 10 | SOL/USD | 78.499 | 57.98 | +0.52% | 2.38x |
| 11 | XMR/USD | 71.950 | 366.89 | +0.66% | 1.39x |
| 12 | AAVE/USD | 63.583 | 95.1 | -0.28% | 2.30x |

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

- Persisted scans: 4612; predictions: 45208; observations: 2787163.
- Matured sampled outcomes across 1/6/24/48h: 134748; gap abstentions: 42086. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50367347658 · **Generation:** 4612 · **Legacy run:** 50367347658
**Main quote time:** 2026-12-18T19:13:01.691496+00:00 · **Legacy report time:** 2026-12-18T19:13:31.113362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3417 | 104.25 | +0.51% | 2.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 57.98 | 94.90 | +0.52% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 27.614 | 94.35 | +0.69% | 0.94x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | MON/USD ⭐ | 0.0086 | 92.39 | +0.23% | 1.18x | STRONG 86/100 | HIGH 68/100 | Watch |
| 5 | SUI/USD | 0.5884 | 90.32 | +0.34% | 0.72x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1500.85 | 87.41 | +0.35% | 0.98x | STRONG 74/100 | HIGH 62/100 | Watch |
| 7 | PUMP/USD | 0.002754 | 84.98 | +0.84% | 1.19x | STRONG 77/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0475967 | 83.30 | +0.28% | 1.05x | STRONG 87/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.75351 | 82.12 | +0.19% | 0.92x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | XMR/USD ⭐ | 366.89 | 79.14 | +0.66% | 1.39x | STRONG 95/100 | HIGH 55/100 | Watch |
| 11 | HYPE/USD | 65.49 | 78.71 | +0.09% | 0.14x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | AAVE/USD | 95.1 | 75.21 | -0.28% | 2.30x | MODERATE 68/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3441 | 97.53 | +0.51% | 2.35x | 14912 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 57.96 | 96.96 | +0.52% | 2.38x | 38353 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0475965 | 96.49 | +0.28% | 1.05x | 7747 | STRONG 93/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD | 163.5413 | 88.89 | +0.11% | 3.27x | 7740 | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.1797 | 84.45 | +0.46% | 3.86x | 5002 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD ⭐ | 0.00861 | 83.55 | +0.23% | 1.18x | 10404 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 7 | XMR/USD ⭐ | 367.01 | 83.36 | +0.66% | 1.39x | 11201 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, SOL/USD, MON/USD, XDG/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
