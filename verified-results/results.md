# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:54:12.409233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52763405069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 14f019819b2c3028b754968dc377ef3a2b6334a7 (atomic ledger/results publication)
**Ledger generation:** 5947 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4446 | 101.646 | 99.795 | +7.24% | +0.10% | 1.13x | 0.4 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 952.77 | 97.780 | 97.584 | +10.17% | +0.09% | 0.97x | 4.8 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04312 | 93.796 | 89.984 | +5.66% | +0.30% | 1.23x | 9.3 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003539 | 90.074 | 92.256 | +8.00% | -0.06% | 0.81x | 5.7 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11704 | 85.476 | 71.243 | +2.99% | -0.15% | 4.05x | 9.4 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1576.98 | 81.945 | 73.555 | +2.66% | +0.19% | 1.74x | 0.1 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1256 | 79.193 | 79.685 | +7.53% | +0.08% | 0.91x | 8.0 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6748 | 69.549 | 73.194 | +3.58% | +0.50% | 0.38x | 5.8 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.3 | 66.340 | 65.975 | +1.69% | +0.23% | 0.92x | 1.7 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5602 | 62.160 | 60.950 | +2.15% | -0.07% | 1.16x | 1.8 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5384 | 60.779 | 61.317 | +3.88% | -0.15% | 1.02x | 1.9 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75459 | 57.629 | 59.575 | +0.66% | +0.13% | 0.74x | 0.1 | 2026-12-30T13:54:06.714243+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.795 | 2.4446 | +0.10% | 1.13x |
| 2 | ZEC/USD | 97.584 | 952.77 | +0.09% | 0.97x |
| 3 | PENGU/USD | 92.256 | 0.003539 | -0.06% | 0.81x |
| 4 | NIGHT/USD | 89.984 | 0.04312 | +0.30% | 1.23x |
| 5 | ENA/USD | 79.685 | 0.1256 | +0.08% | 0.91x |
| 6 | ETH/USD | 73.555 | 1576.98 | +0.19% | 1.74x |
| 7 | UNI/USD | 73.194 | 4.6748 | +0.50% | 0.38x |
| 8 | ALGO/USD | 71.243 | 0.11704 | -0.15% | 4.05x |
| 9 | SOL/USD | 65.975 | 60.3 | +0.23% | 0.92x |
| 10 | DOT/USD | 61.317 | 0.5384 | -0.15% | 1.02x |
| 11 | SUI/USD | 60.950 | 0.5602 | -0.07% | 1.16x |
| 12 | XRP/USD | 59.575 | 0.75459 | +0.13% | 0.74x |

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

- Persisted scans: 5947; predictions: 57394; observations: 3591470.
- Matured sampled outcomes across 1/6/24/48h: 175017; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52763405069 · **Generation:** 5947 · **Legacy run:** 52763405069
**Main quote time:** 2026-12-30T13:54:12.409233+00:00 · **Legacy report time:** 2026-12-30T13:54:44.402916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4446 | 101.65 | +0.10% | 1.13x | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 952.77 | 97.78 | +0.09% | 0.97x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04312 | 93.80 | +0.30% | 1.23x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | PENGU/USD | 0.003539 | 90.07 | -0.06% | 0.81x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.11704 | 85.48 | -0.15% | 4.05x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1576.98 | 81.94 | +0.19% | 1.74x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD | 0.1256 | 79.19 | +0.08% | 0.91x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 4.6748 | 69.55 | +0.50% | 0.38x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.3 | 66.34 | +0.23% | 0.92x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5602 | 62.16 | -0.07% | 1.16x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | DOT/USD | 0.5384 | 60.78 | -0.15% | 1.02x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 12 | XRP/USD | 0.75459 | 57.63 | +0.13% | 0.74x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10126 | 100.00 | +1.49% | 1.07x | 17140 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04315 | 97.19 | +0.30% | 1.23x | 34922 | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD | 0.003537 | 96.03 | +1.01% | 6.78x | 6143 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.4451 | 92.66 | +0.10% | 1.13x | 23992 | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1577.4 | 87.61 | +0.19% | 1.74x | 40074 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, NIGHT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
