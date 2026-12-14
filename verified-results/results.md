# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T06:32:26.618151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49226748031
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d807ebdd1dae308a33ddf0387c5ae2b12c1a3b3 (atomic ledger/results publication)
**Ledger generation:** 4078 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00757 | 79.537 | 68.083 | +11.98% | +0.40% | 1.94x | 26.4 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ETH/USD | 1485.67 | 76.887 | 62.842 | +1.13% | -0.19% | 3.25x | 0.1 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 58.17 | 76.871 | 63.160 | +1.29% | -0.26% | 3.72x | 1.7 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7729 | 69.111 | 61.084 | +5.49% | -1.39% | 12.67x | 18.1 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | XDC/USD | 0.02493 | 65.374 | 52.574 | +4.18% | -0.44% | 3.41x | 16.1 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.08001 | 63.023 | 57.976 | +6.07% | -0.09% | 1.55x | 31.3 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | LINK/USD | 7.34087 | 62.017 | 47.798 | +1.85% | -0.16% | 3.28x | 3.5 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.61 | 58.599 | 55.200 | +0.26% | -0.26% | 1.47x | 3.2 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DOT/USD | 0.567 | 58.479 | 44.272 | +1.92% | -0.16% | 2.64x | 3.5 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04815 | 56.795 | 45.608 | +1.99% | -0.76% | 5.17x | 2.1 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5812 | 55.044 | 41.930 | +0.69% | -0.38% | 5.18x | 1.7 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78788 | 53.444 | 57.369 | +0.37% | -0.41% | 0.81x | 0.4 | 2026-12-14T06:32:18.727668+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.083 | 0.00757 | +0.40% | 1.94x |
| 2 | SOL/USD | 63.160 | 58.17 | -0.26% | 3.72x |
| 3 | ETH/USD | 62.842 | 1485.67 | -0.19% | 3.25x |
| 4 | TRUMP/USD | 61.084 | 0.7729 | -1.39% | 12.67x |
| 5 | TRUST/USD | 57.976 | 0.08001 | -0.09% | 1.55x |
| 6 | XRP/USD | 57.369 | 0.78788 | -0.41% | 0.81x |
| 7 | HYPE/USD | 55.200 | 61.61 | -0.26% | 1.47x |
| 8 | XDC/USD | 52.574 | 0.02493 | -0.44% | 3.41x |
| 9 | LINK/USD | 47.798 | 7.34087 | -0.16% | 3.28x |
| 10 | HBAR/USD | 45.608 | 0.04815 | -0.76% | 5.17x |
| 11 | DOT/USD | 44.272 | 0.567 | -0.16% | 2.64x |
| 12 | SUI/USD | 41.930 | 0.5812 | -0.38% | 5.18x |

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

- Persisted scans: 4078; predictions: 39134; observations: 2467312.
- Matured sampled outcomes across 1/6/24/48h: 115934; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49226748031 · **Generation:** 4078 · **Legacy run:** 49226748031
**Main quote time:** 2026-12-14T06:32:26.618151+00:00 · **Legacy report time:** 2026-12-14T06:33:09.490487+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00757 | 79.54 | +0.40% | 1.94x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | ETH/USD | 1485.67 | 76.89 | -0.19% | 3.25x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 58.17 | 76.87 | -0.26% | 3.72x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD | 0.7729 | 69.11 | -1.39% | 12.67x | MODERATE 60/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | XDC/USD | 0.02493 | 65.37 | -0.44% | 3.41x | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 6 | TRUST/USD | 0.08001 | 63.02 | -0.09% | 1.55x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 7 | LINK/USD | 7.34087 | 62.02 | -0.16% | 3.28x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 8 | HYPE/USD | 61.61 | 58.60 | -0.26% | 1.47x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | DOT/USD | 0.567 | 58.48 | -0.16% | 2.64x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 10 | HBAR/USD | 0.04815 | 56.80 | -0.76% | 5.17x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | SUI/USD | 0.5812 | 55.04 | -0.38% | 5.18x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.78788 | 53.44 | -0.41% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00763 | 78.78 | +0.40% | 1.94x | 3337 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
