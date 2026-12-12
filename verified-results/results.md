# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T09:45:46.636871+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48958876684
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 57e9b0d67f5e4742a647f9e8db0e81951e4b094a (atomic ledger/results publication)
**Ledger generation:** 3888 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08511 | 76.956 | 56.671 | +4.00% | +1.06% | 3.36x | 14.1 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | STRONG 88/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 22.429 | 73.253 | 60.302 | +2.57% | -0.39% | 2.49x | 5.8 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0987 | 70.422 | 57.919 | +2.49% | -0.40% | 2.45x | 10.1 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ZEC/USD | 742.14 | 69.655 | 78.864 | +3.51% | -0.17% | 0.17x | 1.5 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1331 | 68.779 | 68.832 | +11.38% | +0.23% | 0.88x | 15.0 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | SOL/USD | 57.68 | 64.000 | 58.898 | +0.68% | +0.10% | 1.46x | 1.7 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.58 | 60.882 | 50.950 | +0.49% | -0.15% | 2.07x | 1.7 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 47598.3 | 59.834 | 64.917 | +1.42% | -0.02% | 0.50x | 0.0 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.824 | 58.066 | 55.554 | +2.54% | -0.21% | 1.35x | 5.2 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77793 | 56.481 | 58.408 | +0.50% | -0.08% | 0.85x | 0.1 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1461.64 | 54.080 | 60.793 | +0.89% | -0.08% | 0.37x | 0.8 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.270206 | 52.426 | 46.726 | +0.95% | +0.06% | 1.54x | 1.7 | 2026-12-12T09:45:38.502033+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 78.864 | 742.14 | -0.17% | 0.17x |
| 2 | PONS/USD | 68.832 | 0.1331 | +0.23% | 0.88x |
| 3 | XBT/USD | 64.917 | 47598.3 | -0.02% | 0.50x |
| 4 | ETH/USD | 60.793 | 1461.64 | -0.08% | 0.37x |
| 5 | VVV/USD | 60.302 | 22.429 | -0.39% | 2.49x |
| 6 | SOL/USD | 58.898 | 57.68 | +0.10% | 1.46x |
| 7 | XRP/USD | 58.408 | 0.77793 | -0.08% | 0.85x |
| 8 | ENA/USD | 57.919 | 0.0987 | -0.40% | 2.45x |
| 9 | TRUST/USD | 56.671 | 0.08511 | +1.06% | 3.36x |
| 10 | AVAX/USD | 55.554 | 5.824 | -0.21% | 1.35x |
| 11 | SUI/USD | 50.950 | 0.58 | -0.15% | 2.07x |
| 12 | TRX/USD | 46.726 | 0.270206 | +0.06% | 1.54x |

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

- Persisted scans: 3888; predictions: 36893; observations: 2352973.
- Matured sampled outcomes across 1/6/24/48h: 106721; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 803 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48958876684 · **Generation:** 3888 · **Legacy run:** 48958876684
**Main quote time:** 2026-12-12T09:45:46.636871+00:00 · **Legacy report time:** 2026-12-12T09:46:31.306452+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08511 | 76.96 | +1.06% | 3.36x | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 22.429 | 73.25 | -0.39% | 2.49x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.0987 | 70.42 | -0.40% | 2.45x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 4 | ZEC/USD | 742.14 | 69.66 | -0.17% | 0.17x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | PONS/USD | 0.1331 | 68.78 | +0.23% | 0.88x | MODERATE 59/100 | VERY_HIGH 80/100 | Watch |
| 6 | SOL/USD ⭐ | 57.68 | 64.00 | +0.10% | 1.46x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.58 | 60.88 | -0.15% | 2.07x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 47598.3 | 59.83 | -0.02% | 0.50x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | AVAX/USD | 5.824 | 58.07 | -0.21% | 1.35x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.77793 | 56.48 | -0.08% | 0.85x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | ETH/USD | 1461.64 | 54.08 | -0.08% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD ⭐ | 0.270206 | 52.43 | +0.06% | 1.54x | STRONG 71/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08511 | 84.57 | +1.06% | 3.36x | 4908 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 57.66 | 58.43 | +0.10% | 1.46x | 34493 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.270239 | 52.57 | +0.06% | 1.54x | 4698 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUST/USD, SOL/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
