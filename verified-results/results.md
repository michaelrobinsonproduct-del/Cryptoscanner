# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T11:26:54.630292+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50284452342
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dcdbdbe840aed92e01644cbae85da12eff813807 (atomic ledger/results publication)
**Ledger generation:** 4584 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.34826 | 86.303 | 70.354 | +9.62% | +0.19% | 4.59x | 17.3 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 2 | LINK/USD | 7.58343 | 79.149 | 64.659 | +1.80% | -0.10% | 4.06x | 3.8 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.4902 | 77.814 | 66.551 | +8.43% | -0.75% | 2.90x | 22.5 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | MON/USD | 0.0082 | 75.400 | 59.790 | +2.89% | +0.12% | 2.88x | 24.4 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10386 | 66.410 | 64.457 | +1.76% | +0.07% | 1.16x | 5.8 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.68 | 61.007 | 66.531 | +1.87% | +0.20% | 0.35x | 3.1 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2387 | 58.806 | 56.677 | +0.40% | -0.35% | 1.39x | 2.2 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0458145 | 58.342 | 55.620 | +0.41% | -0.07% | 1.31x | 0.0 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CC/USD | 0.07572 | 56.301 | 63.419 | +3.46% | -0.53% | 0.55x | 1.3 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.0083 | 54.465 | 42.895 | +0.87% | -0.33% | 2.32x | 4.5 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BLESS/USD | 0.009783 | 49.406 | 62.050 | +7.73% | -1.23% | 0.35x | 37.9 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5602 | 48.817 | 56.867 | +0.39% | -0.28% | 0.34x | 1.8 | 2026-12-18T11:26:46.365006+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRV/USD | 70.354 | 0.34826 | +0.19% | 4.59x |
| 2 | ICNT/USD | 66.551 | 0.4902 | -0.75% | 2.90x |
| 3 | HYPE/USD | 66.531 | 63.68 | +0.20% | 0.35x |
| 4 | LINK/USD | 64.659 | 7.58343 | -0.10% | 4.06x |
| 5 | ALGO/USD | 64.457 | 0.10386 | +0.07% | 1.16x |
| 6 | CC/USD | 63.419 | 0.07572 | -0.53% | 0.55x |
| 7 | BLESS/USD | 62.050 | 0.009783 | -1.23% | 0.35x |
| 8 | MON/USD | 59.790 | 0.0082 | +0.12% | 2.88x |
| 9 | SUI/USD | 56.867 | 0.5602 | -0.28% | 0.34x |
| 10 | NEAR/USD | 56.677 | 2.2387 | -0.35% | 1.39x |
| 11 | XDG/USD | 55.620 | 0.0458145 | -0.07% | 1.31x |
| 12 | UNI/USD | 42.895 | 4.0083 | -0.33% | 2.32x |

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

- Persisted scans: 4584; predictions: 44877; observations: 2770323.
- Matured sampled outcomes across 1/6/24/48h: 134335; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50284452342 · **Generation:** 4584 · **Legacy run:** 50284452342
**Main quote time:** 2026-12-18T11:26:54.630292+00:00 · **Legacy report time:** 2026-12-18T11:27:31.129050+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.34826 | 86.30 | +0.19% | 4.59x | STRONG 93/100 | HIGH 66/100 | Watch |
| 2 | LINK/USD | 7.58343 | 79.15 | -0.10% | 4.06x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | ICNT/USD | 0.4902 | 77.81 | -0.75% | 2.90x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | MON/USD ⭐ | 0.0082 | 75.40 | +0.12% | 2.88x | STRONG 83/100 | HIGH 67/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.10386 | 66.41 | +0.07% | 1.16x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 63.68 | 61.01 | +0.20% | 0.35x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.2387 | 58.81 | -0.35% | 1.39x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0458145 | 58.34 | -0.07% | 1.31x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | CC/USD | 0.07572 | 56.30 | -0.53% | 0.55x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 4.0083 | 54.46 | -0.33% | 2.32x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | BLESS/USD | 0.009783 | 49.41 | -1.23% | 0.35x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 12 | SUI/USD | 0.5602 | 48.82 | -0.28% | 0.34x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.094126 | 80.97 | +3.20% | 3.07x | 21115 | STRONG 95/100 | HIGH 65/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.0082 | 77.60 | +0.12% | 2.88x | 11259 | STRONG 84/100 | HIGH 67/100 | Watch |
| 3 | DRV/USD ⭐ | 0.34826 | 74.99 | +0.19% | 4.59x | 1923 | STRONG 87/100 | HIGH 66/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10385 | 64.26 | +0.07% | 1.16x | 12041 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DRV/USD, MON/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
