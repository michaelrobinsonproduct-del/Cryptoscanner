# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:48:02.290156+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49542914435
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1571add767f2962622ea9b73d3b5fa9ffe72f3aa (atomic ledger/results publication)
**Ledger generation:** 4245 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 586; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09964 | 103.949 | 91.089 | +9.49% | -0.43% | 14.63x | 15.1 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | QNT/USD | 116.82 | 101.160 | 79.272 | +5.06% | +1.62% | 2.38x | 5.1 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SAPIEN/USD | 0.04221 | 96.306 | 74.431 | +9.86% | +1.38% | 3.29x | 4.7 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | MON/USD | 0.00777 | 85.568 | 79.660 | +6.88% | +0.65% | 1.27x | 12.9 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.75835 | 85.347 | 66.850 | +1.74% | +0.70% | 8.33x | 0.7 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.122386 | 84.452 | 71.755 | +3.98% | +0.80% | 1.87x | 6.5 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NIGHT/USD | 0.0363 | 83.369 | 85.330 | +5.49% | -0.44% | 1.02x | 5.5 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5628 | 82.770 | 62.213 | +3.99% | +1.11% | 7.04x | 1.8 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 96/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1402.48 | 82.321 | 64.537 | +1.37% | +0.56% | 2.92x | 0.1 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ZEC/USD | 638.74 | 81.607 | 60.832 | +0.96% | +1.15% | 5.93x | 1.7 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | CC/USD | 0.07353 | 81.171 | 70.081 | +5.12% | +0.56% | 1.83x | 6.8 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ENA/USD | 0.1052 | 80.323 | 78.621 | +5.73% | +0.09% | 1.12x | 9.5 | 2026-12-15T12:47:53.630990+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.089 | 0.09964 | -0.43% | 14.63x |
| 2 | NIGHT/USD | 85.330 | 0.0363 | -0.44% | 1.02x |
| 3 | MON/USD | 79.660 | 0.00777 | +0.65% | 1.27x |
| 4 | QNT/USD | 79.272 | 116.82 | +1.62% | 2.38x |
| 5 | ENA/USD | 78.621 | 0.1052 | +0.09% | 1.12x |
| 6 | SAPIEN/USD | 74.431 | 0.04221 | +1.38% | 3.29x |
| 7 | ADA/USD | 71.755 | 0.122386 | +0.80% | 1.87x |
| 8 | CC/USD | 70.081 | 0.07353 | +0.56% | 1.83x |
| 9 | XRP/USD | 66.850 | 0.75835 | +0.70% | 8.33x |
| 10 | ETH/USD | 64.537 | 1402.48 | +0.56% | 2.92x |
| 11 | DOT/USD | 62.213 | 0.5628 | +1.11% | 7.04x |
| 12 | ZEC/USD | 60.832 | 638.74 | +1.15% | 5.93x |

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

- Persisted scans: 4245; predictions: 40852; observations: 2567604.
- Matured sampled outcomes across 1/6/24/48h: 121625; gap abstentions: 37247. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49542914435 · **Generation:** 4245 · **Legacy run:** 49542914435
**Main quote time:** 2026-12-15T12:48:02.290156+00:00 · **Legacy report time:** 2026-12-15T12:48:30.227455+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09964 | 103.95 | -0.43% | 14.63x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | QNT/USD ⭐ | 116.82 | 101.16 | +1.62% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SAPIEN/USD ⭐ | 0.04221 | 96.31 | +1.38% | 3.29x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00777 | 85.57 | +0.65% | 1.27x | STRONG 83/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.75835 | 85.35 | +0.70% | 8.33x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.122386 | 84.45 | +0.80% | 1.87x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD | 0.0363 | 83.37 | -0.44% | 1.02x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 8 | DOT/USD | 0.5628 | 82.77 | +1.11% | 7.04x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 9 | ETH/USD | 1402.48 | 82.32 | +0.56% | 2.92x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | ZEC/USD | 638.74 | 81.61 | +1.15% | 5.93x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 11 | CC/USD ⭐ | 0.07353 | 81.17 | +0.56% | 1.83x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 12 | ENA/USD ⭐ | 0.1052 | 80.32 | +0.09% | 1.12x | STRONG 75/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 116.72 | 94.92 | +1.62% | 2.38x | 6917 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.04239 | 88.76 | +1.38% | 3.29x | 4994 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ARB/USD | 0.101 | 86.93 | +0.80% | 4.53x | 2826 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.122286 | 86.48 | +0.80% | 1.87x | 7552 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | USELESS/USD | 0.08561 | 84.44 | +3.42% | 1.83x | 2866 | STRONG 77/100 | VERY_HIGH 82/100 | Watch |
| 6 | MON/USD ⭐ | 0.00777 | 79.66 | +0.65% | 1.27x | 7483 | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | CC/USD ⭐ | 0.07353 | 79.59 | +0.56% | 1.83x | 5886 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | ENA/USD ⭐ | 0.105 | 78.74 | +0.09% | 1.12x | 4286 | STRONG 74/100 | HIGH 62/100 | Watch |
| 9 | PEARL/USD | 1.5257 | 78.40 | +1.13% | 1.46x | 6795 | STRONG 79/100 | HIGH 66/100 | Watch |

**Same-run overlap:** QNT/USD, SAPIEN/USD, MON/USD, ADA/USD, CC/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
