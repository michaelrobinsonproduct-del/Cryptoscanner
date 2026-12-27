# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T18:16:22.481107+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52150145348
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 49023d5270a58d238bf7469b66685056668770b2 (atomic ledger/results publication)
**Ledger generation:** 5595 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 826.58 | 91.576 | 73.772 | +2.85% | +0.66% | 2.45x | 2.4 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 399.18 | 91.148 | 71.113 | +2.59% | +1.01% | 3.35x | 4.0 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.14 | 83.846 | 67.617 | +2.04% | +0.25% | 6.19x | 3.3 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1607.67 | 82.865 | 68.076 | +1.87% | -0.04% | 18.57x | 0.1 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 50166.6 | 82.600 | 67.322 | +1.76% | +0.06% | 6.96x | 0.0 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80811 | 74.400 | 58.402 | +0.50% | +0.20% | 20.81x | 0.2 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5799 | 71.028 | 53.515 | +1.70% | +0.50% | 14.91x | 1.7 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | NIGHT/USD | 0.03998 | 70.189 | 69.879 | +4.28% | +0.13% | 0.97x | 5.0 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003462 | 70.086 | 76.195 | +10.64% | -0.52% | 0.65x | 11.6 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.71672 | 66.822 | 66.291 | +4.01% | +0.41% | 0.85x | 10.0 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04764 | 64.230 | 47.121 | +2.36% | +0.42% | 14.59x | 4.2 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 12 | HYPE/USD | 70.2 | 59.878 | 55.149 | +1.02% | -0.03% | 1.49x | 1.4 | 2026-12-27T18:16:15.476701+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 76.195 | 0.003462 | -0.52% | 0.65x |
| 2 | ZEC/USD | 73.772 | 826.58 | +0.66% | 2.45x |
| 3 | XMR/USD | 71.113 | 399.18 | +1.01% | 3.35x |
| 4 | NIGHT/USD | 69.879 | 0.03998 | +0.13% | 0.97x |
| 5 | ETH/USD | 68.076 | 1607.67 | -0.04% | 18.57x |
| 6 | SOL/USD | 67.617 | 61.14 | +0.25% | 6.19x |
| 7 | XBT/USD | 67.322 | 50166.6 | +0.06% | 6.96x |
| 8 | DGAI/USD | 66.291 | 0.71672 | +0.41% | 0.85x |
| 9 | XRP/USD | 58.402 | 0.80811 | +0.20% | 20.81x |
| 10 | HYPE/USD | 55.149 | 70.2 | -0.03% | 1.49x |
| 11 | SUI/USD | 53.515 | 0.5799 | +0.50% | 14.91x |
| 12 | HBAR/USD | 47.121 | 0.04764 | +0.42% | 14.59x |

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

- Persisted scans: 5595; predictions: 54012; observations: 3378675.
- Matured sampled outcomes across 1/6/24/48h: 163843; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52150145348 · **Generation:** 5595 · **Legacy run:** 52150145348
**Main quote time:** 2026-12-27T18:16:22.481107+00:00 · **Legacy report time:** 2026-12-27T18:16:47.228396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 826.58 | 91.58 | +0.66% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 399.18 | 91.15 | +1.01% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.14 | 83.85 | +0.25% | 6.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1607.67 | 82.86 | -0.04% | 18.57x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD ⭐ | 50166.6 | 82.60 | +0.06% | 6.96x | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.80811 | 74.40 | +0.20% | 20.81x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5799 | 71.03 | +0.50% | 14.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | NIGHT/USD | 0.03998 | 70.19 | +0.13% | 0.97x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD | 0.003462 | 70.09 | -0.52% | 0.65x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 10 | DGAI/USD | 0.71672 | 66.82 | +0.41% | 0.85x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 11 | HBAR/USD ⭐ | 0.04764 | 64.23 | +0.42% | 14.59x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 12 | HYPE/USD | 70.2 | 59.88 | -0.03% | 1.49x | MODERATE 50/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 399.18 | 93.58 | +1.01% | 3.35x | 9405 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 827.27 | 89.26 | +0.66% | 2.45x | 16421 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.15 | 82.10 | +0.25% | 6.19x | 22999 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 50177.2 | 81.53 | +0.06% | 6.96x | 114794 | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5796 | 69.94 | +0.50% | 14.91x | 3626 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HBAR/USD ⭐ | 0.04769 | 67.99 | +0.42% | 14.59x | 2503 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.80836 | 64.79 | +0.20% | 20.81x | 14990 | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 186.2304 | 64.57 | +0.39% | 3.46x | 15220 | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 4.6462 | 58.87 | +0.55% | 1.02x | 6517 | MODERATE 59/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ZEC/USD, XMR/USD, SOL/USD, XBT/USD, XRP/USD, SUI/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
