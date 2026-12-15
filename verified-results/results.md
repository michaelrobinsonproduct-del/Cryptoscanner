# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:58:46.885713+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49568817715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b8ddd136d022e5ea582dc86f5d478ef863462d3 (atomic ledger/results publication)
**Ledger generation:** 4258 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09796 | 94.285 | 95.914 | +7.65% | +0.36% | 0.66x | 8.2 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CC/USD | 0.07453 | 93.546 | 80.223 | +6.55% | -0.34% | 2.63x | 8.1 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00765 | 75.110 | 70.865 | +5.23% | +0.66% | 1.09x | 13.1 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03534 | 74.929 | 65.778 | +2.70% | -0.08% | 1.96x | 5.7 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5363 | 71.674 | 73.931 | +5.64% | +0.08% | 0.74x | 3.3 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | QNT/USD | 116.16 | 68.979 | 73.463 | +4.47% | +0.75% | 0.17x | 10.3 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.61 | 67.145 | 61.308 | +1.13% | +0.55% | 1.31x | 3.2 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75003 | 60.589 | 58.634 | +0.62% | +0.55% | 0.92x | 1.5 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | INJ/USD | 4.78 | 60.363 | 62.969 | +3.40% | +0.00% | 0.74x | 6.3 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1390.13 | 59.125 | 56.525 | +0.47% | +0.93% | 0.80x | 3.6 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XAUT/USD | 3680.9 | 58.595 | 42.110 | +0.93% | +0.30% | 3.06x | 0.5 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ADA/USD | 0.120982 | 58.259 | 63.436 | +2.79% | +0.31% | 0.33x | 6.9 | 2026-12-15T14:58:39.859958+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.914 | 0.09796 | +0.36% | 0.66x |
| 2 | CC/USD | 80.223 | 0.07453 | -0.34% | 2.63x |
| 3 | PEARL/USD | 73.931 | 1.5363 | +0.08% | 0.74x |
| 4 | QNT/USD | 73.463 | 116.16 | +0.75% | 0.17x |
| 5 | MON/USD | 70.865 | 0.00765 | +0.66% | 1.09x |
| 6 | NIGHT/USD | 65.778 | 0.03534 | -0.08% | 1.96x |
| 7 | ADA/USD | 63.436 | 0.120982 | +0.31% | 0.33x |
| 8 | INJ/USD | 62.969 | 4.78 | +0.00% | 0.74x |
| 9 | HYPE/USD | 61.308 | 61.61 | +0.55% | 1.31x |
| 10 | XRP/USD | 58.634 | 0.75003 | +0.55% | 0.92x |
| 11 | ETH/USD | 56.525 | 1390.13 | +0.93% | 0.80x |
| 12 | XAUT/USD | 42.110 | 3680.9 | +0.30% | 3.06x |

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

- Persisted scans: 4258; predictions: 41008; observations: 2575275.
- Matured sampled outcomes across 1/6/24/48h: 121781; gap abstentions: 37648. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49568817715 · **Generation:** 4258 · **Legacy run:** 49568817715
**Main quote time:** 2026-12-15T14:58:46.885713+00:00 · **Legacy report time:** 2026-12-15T14:59:16.940637+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09796 | 94.29 | +0.36% | 0.66x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | CC/USD | 0.07453 | 93.55 | -0.34% | 2.63x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | MON/USD ⭐ | 0.00765 | 75.11 | +0.66% | 1.09x | STRONG 78/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.03534 | 74.93 | -0.08% | 1.96x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD | 1.5363 | 71.67 | +0.08% | 0.74x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 6 | QNT/USD | 116.16 | 68.98 | +0.75% | 0.17x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD | 61.61 | 67.14 | +0.55% | 1.31x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.75003 | 60.59 | +0.55% | 0.92x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | INJ/USD | 4.78 | 60.36 | +0.00% | 0.74x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1390.13 | 59.12 | +0.93% | 0.80x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | XAUT/USD | 3680.9 | 58.59 | +0.30% | 3.06x | STRONG 84/100 | HIGH 60/100 | Watch |
| 12 | ADA/USD | 0.120982 | 58.26 | +0.31% | 0.33x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.139753 | 84.36 | +1.54% | 1.79x | 11198 | STRONG 72/100 | VERY_HIGH 77/100 | Watch |
| 2 | MON/USD ⭐ | 0.00765 | 78.85 | +0.66% | 1.09x | 7445 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | TRUMP/USD | 0.754 | 75.18 | +1.19% | 11.32x | 3676 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 4 | FUN/USD | 0.00935 | 68.78 | +0.65% | 1.56x | 2590 | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
