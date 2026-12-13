# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T09:31:11.514153+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49092450515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d7b8e636c7b0ecb7b32b6f387b33df517a54bd2 (atomic ledger/results publication)
**Ledger generation:** 3991 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9933 | 92.495 | 74.928 | +5.46% | +0.51% | 4.73x | 6.5 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 58 | 81.159 | 65.296 | +1.59% | +0.17% | 4.03x | 1.7 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1487.18 | 79.326 | 69.216 | +2.04% | +0.18% | 1.92x | 0.1 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 23.487 | 79.305 | 71.977 | +5.47% | -0.68% | 2.07x | 8.9 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.5628 | 74.916 | 72.304 | +6.90% | +0.98% | 0.77x | 11.4 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0487647 | 72.934 | 58.004 | +2.54% | -0.01% | 20.10x | 0.4 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ICNT/USD | 0.3104 | 70.638 | 71.700 | +9.60% | +0.71% | 0.54x | 16.2 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XBT/USD | 48279.2 | 69.154 | 64.938 | +1.42% | +0.20% | 1.32x | 0.0 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HYPE/USD | 60.96 | 66.999 | 73.897 | +2.82% | -0.05% | 0.33x | 1.6 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | KAS/USD | 0.02473 | 66.720 | 74.973 | +11.00% | -0.20% | 0.28x | 16.2 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.62e-06 | 66.287 | 52.251 | +2.40% | -0.19% | 2.76x | 2.8 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LTC/USD | 40.61 | 63.612 | 66.066 | +1.93% | +0.32% | 0.59x | 4.9 | 2026-12-13T09:31:02.940905+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAS/USD | 74.973 | 0.02473 | -0.20% | 0.28x |
| 2 | UNI/USD | 74.928 | 3.9933 | +0.51% | 4.73x |
| 3 | HYPE/USD | 73.897 | 60.96 | -0.05% | 0.33x |
| 4 | PIEVERSE/USD | 72.304 | 4.5628 | +0.98% | 0.77x |
| 5 | VVV/USD | 71.977 | 23.487 | -0.68% | 2.07x |
| 6 | ICNT/USD | 71.700 | 0.3104 | +0.71% | 0.54x |
| 7 | ETH/USD | 69.216 | 1487.18 | +0.18% | 1.92x |
| 8 | LTC/USD | 66.066 | 40.61 | +0.32% | 0.59x |
| 9 | SOL/USD | 65.296 | 58 | +0.17% | 4.03x |
| 10 | XBT/USD | 64.938 | 48279.2 | +0.20% | 1.32x |
| 11 | XDG/USD | 58.004 | 0.0487647 | -0.01% | 20.10x |
| 12 | PEPE/USD | 52.251 | 3.62e-06 | -0.19% | 2.76x |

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

- Persisted scans: 3991; predictions: 38120; observations: 2414938.
- Matured sampled outcomes across 1/6/24/48h: 111631; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 928 (sampled only; not a success-rate estimate).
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

**Writer:** 49092450515 · **Generation:** 3991 · **Legacy run:** 49092450515
**Main quote time:** 2026-12-13T09:31:11.514153+00:00 · **Legacy report time:** 2026-12-13T09:31:51.692479+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9933 | 92.50 | +0.51% | 4.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD | 58 | 81.16 | +0.17% | 4.03x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1487.18 | 79.33 | +0.18% | 1.92x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 23.487 | 79.30 | -0.68% | 2.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | PIEVERSE/USD | 4.5628 | 74.92 | +0.98% | 0.77x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 6 | XDG/USD | 0.0487647 | 72.93 | -0.01% | 20.10x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | ICNT/USD | 0.3104 | 70.64 | +0.71% | 0.54x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 8 | XBT/USD | 48279.2 | 69.15 | +0.20% | 1.32x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | HYPE/USD | 60.96 | 67.00 | -0.05% | 0.33x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | KAS/USD | 0.02473 | 66.72 | -0.20% | 0.28x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | PEPE/USD | 3.62e-06 | 66.29 | -0.19% | 2.76x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | LTC/USD | 40.61 | 63.61 | +0.32% | 0.59x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9933 | 89.97 | +0.51% | 4.73x | 7841 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1486.66 | 80.09 | +0.18% | 1.92x | 27403 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
