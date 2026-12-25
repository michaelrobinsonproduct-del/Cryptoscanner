# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T19:41:39.082949+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51837254188
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b3f1f624971d41479a9a08ac6509a376bf122ef5 (atomic ledger/results publication)
**Ledger generation:** 5405 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 400.41 | 88.129 | 81.236 | +4.23% | +0.69% | 1.34x | 6.7 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.71326 | 81.181 | 80.742 | +8.36% | +0.20% | 0.95x | 16.1 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1576.11 | 77.375 | 62.011 | +1.01% | +0.10% | 2.49x | 0.1 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.106315 | 75.600 | 72.697 | +10.92% | +1.30% | 0.64x | 20.4 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81512 | 68.194 | 58.981 | +0.58% | +0.12% | 1.86x | 0.1 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 49423.4 | 64.740 | 58.411 | +0.49% | +0.06% | 1.60x | 0.0 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03775 | 57.489 | 64.552 | +3.97% | -0.32% | 0.45x | 2.6 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08555 | 55.427 | 64.066 | +3.70% | -0.56% | 0.41x | 1.2 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4626 | 46.701 | 41.027 | +1.18% | +0.08% | 1.53x | 6.2 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 10 | BNB/USD | 464.85 | 32.959 | 36.400 | +0.31% | -0.02% | 0.66x | 1.9 | 2026-12-25T19:41:30.414626+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 81.236 | 400.41 | +0.69% | 1.34x |
| 2 | DGAI/USD | 80.742 | 0.71326 | +0.20% | 0.95x |
| 3 | CAP/USD | 72.697 | 0.106315 | +1.30% | 0.64x |
| 4 | NIGHT/USD | 64.552 | 0.03775 | -0.32% | 0.45x |
| 5 | CC/USD | 64.066 | 0.08555 | -0.56% | 0.41x |
| 6 | ETH/USD | 62.011 | 1576.11 | +0.10% | 2.49x |
| 7 | XRP/USD | 58.981 | 0.81512 | +0.12% | 1.86x |
| 8 | XBT/USD | 58.411 | 49423.4 | +0.06% | 1.60x |
| 9 | PEARL/USD | 41.027 | 1.4626 | +0.08% | 1.53x |
| 10 | BNB/USD | 36.400 | 464.85 | -0.02% | 0.66x |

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

- Persisted scans: 5405; predictions: 52534; observations: 3264025.
- Matured sampled outcomes across 1/6/24/48h: 156745; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51837254188 · **Generation:** 5405 · **Legacy run:** 51837254188
**Main quote time:** 2026-12-25T19:41:39.082949+00:00 · **Legacy report time:** 2026-12-25T19:42:11.411472+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 400.41 | 88.13 | +0.69% | 1.34x | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD | 0.71326 | 81.18 | +0.20% | 0.95x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD ⭐ | 1576.11 | 77.38 | +0.10% | 2.49x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.106315 | 75.60 | +1.30% | 0.64x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 5 | XRP/USD ⭐ | 0.81512 | 68.19 | +0.12% | 1.86x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 49423.4 | 64.74 | +0.06% | 1.60x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | NIGHT/USD | 0.03775 | 57.49 | -0.32% | 0.45x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CC/USD | 0.08555 | 55.43 | -0.56% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4626 | 46.70 | +0.08% | 1.53x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 10 | BNB/USD | 464.85 | 32.96 | -0.02% | 0.66x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 400.25 | 88.45 | +0.69% | 1.34x | 11168 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1575.63 | 69.82 | +0.10% | 2.49x | 44459 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.8147 | 61.86 | +0.12% | 1.86x | 26193 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 49416 | 60.23 | +0.06% | 1.60x | 159513 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, ETH/USD, XRP/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
