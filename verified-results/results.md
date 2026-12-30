# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:25:08.873480+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52768549483
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 84bb25077341ac11278094cf52fa38896288f097 (atomic ledger/results publication)
**Ledger generation:** 5950 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.8453 | 120.216 | 92.120 | +7.36% | +2.62% | 6.48x | 11.2 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 967.09 | 116.322 | 96.432 | +11.82% | +0.98% | 11.99x | 7.1 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1590.87 | 98.092 | 79.130 | +3.56% | +0.79% | 3.98x | 1.6 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLD/USD | 0.2554 | 97.740 | 77.997 | +6.46% | +0.95% | 3.43x | 7.8 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PENGU/USD | 0.003529 | 95.620 | 93.372 | +7.69% | +0.48% | 0.98x | 2.8 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.4504 | 93.158 | 97.549 | +7.50% | -0.37% | 0.75x | 4.9 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | CC/USD | 0.09927 | 90.700 | 93.083 | +10.82% | -1.05% | 1.29x | 13.1 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1257 | 90.364 | 76.158 | +7.62% | -0.16% | 4.19x | 15.9 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XBT/USD | 48978.2 | 86.331 | 68.913 | +1.99% | +0.48% | 13.52x | 0.0 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ALGO/USD | 0.11834 | 83.442 | 78.456 | +4.14% | +0.30% | 1.35x | 11.0 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.89 | 82.376 | 66.236 | +1.71% | +0.23% | 7.21x | 1.5 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XRP/USD | 0.75785 | 79.470 | 62.157 | +1.10% | +0.46% | 6.91x | 1.1 | 2026-12-30T14:25:02.958553+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.549 | 2.4504 | -0.37% | 0.75x |
| 2 | ZEC/USD | 96.432 | 967.09 | +0.98% | 11.99x |
| 3 | PENGU/USD | 93.372 | 0.003529 | +0.48% | 0.98x |
| 4 | CC/USD | 93.083 | 0.09927 | -1.05% | 1.29x |
| 5 | UNI/USD | 92.120 | 4.8453 | +2.62% | 6.48x |
| 6 | ETH/USD | 79.130 | 1590.87 | +0.79% | 3.98x |
| 7 | ALGO/USD | 78.456 | 0.11834 | +0.30% | 1.35x |
| 8 | WLD/USD | 77.997 | 0.2554 | +0.95% | 3.43x |
| 9 | ENA/USD | 76.158 | 0.1257 | -0.16% | 4.19x |
| 10 | XBT/USD | 68.913 | 48978.2 | +0.48% | 13.52x |
| 11 | HYPE/USD | 66.236 | 65.89 | +0.23% | 7.21x |
| 12 | XRP/USD | 62.157 | 0.75785 | +0.46% | 6.91x |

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

- Persisted scans: 5950; predictions: 57430; observations: 3593285.
- Matured sampled outcomes across 1/6/24/48h: 175143; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52768549483 · **Generation:** 5950 · **Legacy run:** 52768549483
**Main quote time:** 2026-12-30T14:25:08.873480+00:00 · **Legacy report time:** 2026-12-30T14:25:59.240746+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8453 | 120.22 | +2.62% | 6.48x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 967.09 | 116.32 | +0.98% | 11.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1590.87 | 98.09 | +0.79% | 3.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD ⭐ | 0.2554 | 97.74 | +0.95% | 3.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PENGU/USD | 0.003529 | 95.62 | +0.48% | 0.98x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD | 2.4504 | 93.16 | -0.37% | 0.75x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | CC/USD | 0.09927 | 90.70 | -1.05% | 1.29x | MODERATE 50/100 | VERY_HIGH 71/100 | Watch |
| 8 | ENA/USD | 0.1257 | 90.36 | -0.16% | 4.19x | STRONG 70/100 | HIGH 67/100 | Watch |
| 9 | XBT/USD ⭐ | 48978.2 | 86.33 | +0.48% | 13.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | ALGO/USD ⭐ | 0.11834 | 83.44 | +0.30% | 1.35x | STRONG 92/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 65.89 | 82.38 | +0.23% | 7.21x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 12 | XRP/USD | 0.75785 | 79.47 | +0.46% | 6.91x | STRONG 95/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 968.21 | 100.00 | +0.98% | 11.99x | 63520 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.8419 | 99.48 | +2.62% | 6.48x | 5631 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1590.03 | 99.28 | +0.79% | 3.98x | 41017 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD ⭐ | 0.2549 | 92.14 | +0.95% | 3.43x | 3570 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.11831 | 87.29 | +0.30% | 1.35x | 15055 | STRONG 94/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD | 0.5405 | 85.74 | +0.26% | 7.99x | 8387 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 48962.9 | 84.90 | +0.48% | 13.52x | 125660 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 60.67 | 82.36 | +0.48% | 2.12x | 29881 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | SUI/USD | 0.5626 | 79.85 | +0.23% | 2.02x | 4353 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** UNI/USD, ZEC/USD, ETH/USD, WLD/USD, XBT/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
