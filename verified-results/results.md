# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:37:39.126474+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49541117884
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2efa5f9caf91d048ef1c951d7e1d8394d320331e (atomic ledger/results publication)
**Ledger generation:** 4244 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 586; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09939 | 122.395 | 92.230 | +9.22% | +3.03% | 13.69x | 12.1 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | QNT/USD | 115.97 | 92.969 | 71.341 | +4.30% | +1.33% | 5.03x | 8.6 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03655 | 91.464 | 86.602 | +6.22% | +0.88% | 1.05x | 13.7 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.75754 | 87.171 | 65.165 | +1.63% | +1.40% | 6.57x | 2.5 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ARB/USD | 0.1014 | 85.932 | 63.402 | +4.64% | +1.51% | 3.49x | 19.7 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.12233 | 84.711 | 69.179 | +3.93% | +1.65% | 1.73x | 10.9 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | ENA/USD | 0.106 | 84.178 | 73.670 | +6.53% | +2.01% | 1.05x | 28.3 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SOL/USD | 56.32 | 79.578 | 59.115 | +0.84% | +1.09% | 2.92x | 3.6 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1400.59 | 79.268 | 61.367 | +1.23% | +1.15% | 2.22x | 4.5 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | CC/USD | 0.07348 | 77.219 | 69.531 | +5.05% | +1.00% | 1.27x | 6.8 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.3437 | 75.503 | 64.332 | +2.10% | +1.54% | 1.35x | 10.7 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TAO/USD | 148.3136 | 74.794 | 70.630 | +2.76% | +0.73% | 1.05x | 7.3 | 2026-12-15T12:37:31.225547+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.230 | 0.09939 | +3.03% | 13.69x |
| 2 | NIGHT/USD | 86.602 | 0.03655 | +0.88% | 1.05x |
| 3 | ENA/USD | 73.670 | 0.106 | +2.01% | 1.05x |
| 4 | QNT/USD | 71.341 | 115.97 | +1.33% | 5.03x |
| 5 | TAO/USD | 70.630 | 148.3136 | +0.73% | 1.05x |
| 6 | CC/USD | 69.531 | 0.07348 | +1.00% | 1.27x |
| 7 | ADA/USD | 69.179 | 0.12233 | +1.65% | 1.73x |
| 8 | XRP/USD | 65.165 | 0.75754 | +1.40% | 6.57x |
| 9 | NEAR/USD | 64.332 | 2.3437 | +1.54% | 1.35x |
| 10 | ARB/USD | 63.402 | 0.1014 | +1.51% | 3.49x |
| 11 | ETH/USD | 61.367 | 1400.59 | +1.15% | 2.22x |
| 12 | SOL/USD | 59.115 | 56.32 | +1.09% | 2.92x |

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

- Persisted scans: 4244; predictions: 40840; observations: 2567018.
- Matured sampled outcomes across 1/6/24/48h: 121613; gap abstentions: 37225. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49541117884 · **Generation:** 4244 · **Legacy run:** 49541117884
**Main quote time:** 2026-12-15T12:37:39.126474+00:00 · **Legacy report time:** 2026-12-15T12:38:01.939036+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09939 | 122.40 | +3.03% | 13.69x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | QNT/USD ⭐ | 115.97 | 92.97 | +1.33% | 5.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03655 | 91.46 | +0.88% | 1.05x | STRONG 86/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD | 0.75754 | 87.17 | +1.40% | 6.57x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | ARB/USD ⭐ | 0.1014 | 85.93 | +1.51% | 3.49x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.12233 | 84.71 | +1.65% | 1.73x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 7 | ENA/USD ⭐ | 0.106 | 84.18 | +2.01% | 1.05x | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 8 | SOL/USD | 56.32 | 79.58 | +1.09% | 2.92x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD | 1400.59 | 79.27 | +1.15% | 2.22x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 10 | CC/USD ⭐ | 0.07348 | 77.22 | +1.00% | 1.27x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.3437 | 75.50 | +1.54% | 1.35x | STRONG 78/100 | HIGH 61/100 | Watch |
| 12 | TAO/USD | 148.3136 | 74.79 | +0.73% | 1.05x | STRONG 72/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09936 | 99.96 | +3.03% | 13.69x | 9858 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | STRK/USD | 0.04828 | 94.88 | +7.75% | 4.29x | 8134 | STRONG 92/100 | VERY_HIGH 77/100 | Watch |
| 3 | QNT/USD ⭐ | 115.89 | 91.32 | +1.33% | 5.03x | 6691 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ARB/USD ⭐ | 0.1014 | 88.98 | +1.51% | 3.49x | 2770 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.03655 | 88.82 | +0.88% | 1.05x | 22281 | STRONG 89/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD ⭐ | 0.122422 | 88.12 | +1.65% | 1.73x | 7499 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | DOT/USD | 0.5591 | 87.70 | +2.37% | 3.26x | 11307 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 8 | UNI/USD | 3.926 | 85.36 | +1.62% | 4.71x | 9203 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 9 | ICNT/USD | 0.4542 | 84.07 | +0.60% | 12.36x | 6668 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 10 | ENA/USD ⭐ | 0.1058 | 83.90 | +2.01% | 1.05x | 4141 | STRONG 82/100 | HIGH 68/100 | Watch |
| 11 | CC/USD ⭐ | 0.07348 | 80.02 | +1.00% | 1.27x | 5851 | STRONG 85/100 | HIGH 55/100 | Watch |
| 12 | PEARL/USD | 1.5143 | 75.66 | +0.26% | 1.43x | 6809 | STRONG 78/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ALGO/USD, QNT/USD, NIGHT/USD, ARB/USD, ADA/USD, ENA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
