# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:45:17.422504+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52772091261
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8c7ac3819c5e45421e601bd17d5d56bfb41b2a21 (atomic ledger/results publication)
**Ledger generation:** 5952 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 961.7 | 108.458 | 96.723 | +11.20% | -0.65% | 14.04x | 6.6 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 4.8058 | 106.342 | 94.747 | +6.49% | +0.08% | 2.12x | 6.4 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4713 | 105.608 | 93.107 | +8.41% | -0.50% | 4.11x | 13.8 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003538 | 103.309 | 91.745 | +7.96% | +0.74% | 1.79x | 5.7 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.09748 | 94.534 | 97.660 | +8.82% | -0.98% | 1.18x | 4.1 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1252 | 91.504 | 76.104 | +7.19% | +0.08% | 9.04x | 16.0 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1583.66 | 90.037 | 76.599 | +3.09% | -0.31% | 6.05x | 0.1 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 48882.2 | 82.120 | 67.514 | +1.79% | -0.08% | 5.11x | 0.0 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 60.47 | 81.993 | 67.984 | +1.97% | -0.20% | 4.30x | 1.7 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04279 | 77.183 | 87.794 | +4.85% | -0.49% | 0.18x | 2.3 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.11845 | 76.647 | 82.099 | +4.23% | +0.31% | 0.30x | 5.1 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75499 | 73.017 | 59.220 | +0.72% | -0.24% | 4.06x | 1.6 | 2026-12-30T14:45:11.064936+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.660 | 0.09748 | -0.98% | 1.18x |
| 2 | ZEC/USD | 96.723 | 961.7 | -0.65% | 14.04x |
| 3 | UNI/USD | 94.747 | 4.8058 | +0.08% | 2.12x |
| 4 | NEAR/USD | 93.107 | 2.4713 | -0.50% | 4.11x |
| 5 | PENGU/USD | 91.745 | 0.003538 | +0.74% | 1.79x |
| 6 | NIGHT/USD | 87.794 | 0.04279 | -0.49% | 0.18x |
| 7 | ALGO/USD | 82.099 | 0.11845 | +0.31% | 0.30x |
| 8 | ETH/USD | 76.599 | 1583.66 | -0.31% | 6.05x |
| 9 | ENA/USD | 76.104 | 0.1252 | +0.08% | 9.04x |
| 10 | SOL/USD | 67.984 | 60.47 | -0.20% | 4.30x |
| 11 | XBT/USD | 67.514 | 48882.2 | -0.08% | 5.11x |
| 12 | XRP/USD | 59.220 | 0.75499 | -0.24% | 4.06x |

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

- Persisted scans: 5952; predictions: 57454; observations: 3594494.
- Matured sampled outcomes across 1/6/24/48h: 175212; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52772091261 · **Generation:** 5952 · **Legacy run:** 52772091261
**Main quote time:** 2026-12-30T14:45:17.422504+00:00 · **Legacy report time:** 2026-12-30T14:46:07.166830+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 961.7 | 108.46 | -0.65% | 14.04x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD ⭐ | 4.8058 | 106.34 | +0.08% | 2.12x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.4713 | 105.61 | -0.50% | 4.11x | STRONG 75/100 | HIGH 67/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003538 | 103.31 | +0.74% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD | 0.09748 | 94.53 | -0.98% | 1.18x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1252 | 91.50 | +0.08% | 9.04x | STRONG 96/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1583.66 | 90.04 | -0.31% | 6.05x | STRONG 75/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 48882.2 | 82.12 | -0.08% | 5.11x | STRONG 71/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 60.47 | 81.99 | -0.20% | 4.30x | STRONG 71/100 | HIGH 61/100 | Watch |
| 10 | NIGHT/USD | 0.04279 | 77.18 | -0.49% | 0.18x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 11 | ALGO/USD | 0.11845 | 76.65 | +0.31% | 0.30x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.75499 | 73.02 | -0.24% | 4.06x | MODERATE 67/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8106 | 88.53 | +0.08% | 2.12x | 5870 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003539 | 87.11 | +0.74% | 1.79x | 11025 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1251 | 83.69 | +0.08% | 9.04x | 4194 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, PENGU/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
