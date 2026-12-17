# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T14:13:43.211219+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50071438555
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c0e8173a3d89e2eb2466daf737b8e2b1c0b4d56 (atomic ledger/results publication)
**Ledger generation:** 4498 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.031 | 125.864 | 89.737 | +11.31% | +5.67% | 2.11x | 6.5 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.46902 | 113.405 | 98.093 | +7.38% | +0.06% | 4.24x | 3.8 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5563 | 106.636 | 93.159 | +5.58% | -0.30% | 2.75x | 1.8 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1135 | 102.294 | 88.133 | +10.95% | +0.53% | 2.15x | 17.6 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.127348 | 101.577 | 92.799 | +5.73% | -0.56% | 2.16x | 4.6 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1445.16 | 95.010 | 99.138 | +6.35% | +0.04% | 0.57x | 0.7 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03453 | 86.431 | 92.088 | +6.21% | -0.72% | 0.79x | 8.7 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0457414 | 85.980 | 71.417 | +3.90% | -0.09% | 5.09x | 1.4 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TAO/USD | 159.2927 | 81.706 | 89.351 | +5.34% | -0.15% | 0.31x | 6.1 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 56.81 | 79.694 | 88.506 | +4.91% | -0.28% | 0.26x | 1.8 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | VVV/USD | 26.19 | 79.291 | 86.618 | +5.93% | -0.20% | 0.37x | 2.7 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 45335.8 | 79.061 | 76.554 | +3.08% | -0.41% | 1.46x | 0.0 | 2026-12-17T14:13:36.277099+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.138 | 1445.16 | +0.04% | 0.57x |
| 2 | LINK/USD | 98.093 | 7.46902 | +0.06% | 4.24x |
| 3 | SUI/USD | 93.159 | 0.5563 | -0.30% | 2.75x |
| 4 | ADA/USD | 92.799 | 0.127348 | -0.56% | 2.16x |
| 5 | NIGHT/USD | 92.088 | 0.03453 | -0.72% | 0.79x |
| 6 | GEN/USD | 89.737 | 0.031 | +5.67% | 2.11x |
| 7 | TAO/USD | 89.351 | 159.2927 | -0.15% | 0.31x |
| 8 | SOL/USD | 88.506 | 56.81 | -0.28% | 0.26x |
| 9 | ENA/USD | 88.133 | 0.1135 | +0.53% | 2.15x |
| 10 | VVV/USD | 86.618 | 26.19 | -0.20% | 0.37x |
| 11 | XBT/USD | 76.554 | 45335.8 | -0.41% | 1.46x |
| 12 | XDG/USD | 71.417 | 0.0457414 | -0.09% | 5.09x |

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

- Persisted scans: 4498; predictions: 43848; observations: 2718843.
- Matured sampled outcomes across 1/6/24/48h: 129663; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50071438555 · **Generation:** 4498 · **Legacy run:** 50071438555
**Main quote time:** 2026-12-17T14:13:43.211219+00:00 · **Legacy report time:** 2026-12-17T14:14:18.633075+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.031 | 125.86 | +5.67% | 2.11x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.46902 | 113.41 | +0.06% | 4.24x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5563 | 106.64 | -0.30% | 2.75x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1135 | 102.29 | +0.53% | 2.15x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ADA/USD | 0.127348 | 101.58 | -0.56% | 2.16x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1445.16 | 95.01 | +0.04% | 0.57x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.03453 | 86.43 | -0.72% | 0.79x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0457414 | 85.98 | -0.09% | 5.09x | STRONG 73/100 | HIGH 61/100 | Watch |
| 9 | TAO/USD | 159.2927 | 81.71 | -0.15% | 0.31x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 56.81 | 79.69 | -0.28% | 0.26x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 11 | VVV/USD | 26.19 | 79.29 | -0.20% | 0.37x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 45335.8 | 79.06 | -0.41% | 1.46x | MODERATE 60/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.46902 | 98.64 | +0.06% | 4.24x | 9019 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD | 0.8273 | 92.31 | +0.83% | 2.03x | 5301 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
