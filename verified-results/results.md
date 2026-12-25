# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T23:16:04.115487+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51862154718
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8fecf265dad99d362a9954681aa8a49b698207b8 (atomic ledger/results publication)
**Ledger generation:** 5420 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 414.61 | 108.359 | 95.778 | +7.93% | +1.54% | 1.49x | 8.4 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.105282 | 90.513 | 75.892 | +9.84% | -0.08% | 3.34x | 14.1 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 3 | CC/USD | 0.0888 | 89.840 | 81.954 | +7.64% | +0.56% | 1.51x | 4.5 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 173.6602 | 86.573 | 63.356 | +2.99% | +1.64% | 8.28x | 4.9 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DGAI/USD | 0.70925 | 81.970 | 78.982 | +7.75% | +0.39% | 1.10x | 18.6 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.1296 | 74.456 | 74.222 | +9.29% | +0.70% | 0.68x | 13.1 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03783 | 68.661 | 66.527 | +4.19% | +0.34% | 1.04x | 2.6 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1591.95 | 64.227 | 68.521 | +2.02% | +0.29% | 0.43x | 1.3 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81938 | 62.320 | 62.234 | +1.10% | +0.45% | 0.78x | 1.0 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 49977.2 | 61.936 | 66.293 | +1.61% | +0.14% | 0.49x | 0.0 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 819.02 | 61.045 | 62.993 | +1.34% | +0.39% | 0.61x | 2.8 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 61.48 | 59.328 | 57.504 | +0.47% | +0.29% | 1.04x | 1.6 | 2026-12-25T23:15:56.145090+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.778 | 414.61 | +1.54% | 1.49x |
| 2 | CC/USD | 81.954 | 0.0888 | +0.56% | 1.51x |
| 3 | DGAI/USD | 78.982 | 0.70925 | +0.39% | 1.10x |
| 4 | CAP/USD | 75.892 | 0.105282 | -0.08% | 3.34x |
| 5 | USELESS/USD | 74.222 | 0.1296 | +0.70% | 0.68x |
| 6 | ETH/USD | 68.521 | 1591.95 | +0.29% | 0.43x |
| 7 | NIGHT/USD | 66.527 | 0.03783 | +0.34% | 1.04x |
| 8 | XBT/USD | 66.293 | 49977.2 | +0.14% | 0.49x |
| 9 | TAO/USD | 63.356 | 173.6602 | +1.64% | 8.28x |
| 10 | ZEC/USD | 62.993 | 819.02 | +0.39% | 0.61x |
| 11 | XRP/USD | 62.234 | 0.81938 | +0.45% | 0.78x |
| 12 | SOL/USD | 57.504 | 61.48 | +0.29% | 1.04x |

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

- Persisted scans: 5420; predictions: 52711; observations: 3273070.
- Matured sampled outcomes across 1/6/24/48h: 157443; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51862154718 · **Generation:** 5420 · **Legacy run:** 51862154718
**Main quote time:** 2026-12-25T23:16:04.115487+00:00 · **Legacy report time:** 2026-12-25T23:16:28.983044+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 414.61 | 108.36 | +1.54% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD | 0.105282 | 90.51 | -0.08% | 3.34x | STRONG 70/100 | HIGH 67/100 | Watch |
| 3 | CC/USD ⭐ | 0.0888 | 89.84 | +0.56% | 1.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 173.6602 | 86.57 | +1.64% | 8.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD ⭐ | 0.70925 | 81.97 | +0.39% | 1.10x | STRONG 81/100 | HIGH 68/100 | Watch |
| 6 | USELESS/USD | 0.1296 | 74.46 | +0.70% | 0.68x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03783 | 68.66 | +0.34% | 1.04x | STRONG 79/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1591.95 | 64.23 | +0.29% | 0.43x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.81938 | 62.32 | +0.45% | 0.78x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 49977.2 | 61.94 | +0.14% | 0.49x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 819.02 | 61.05 | +0.39% | 0.61x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 61.48 | 59.33 | +0.29% | 1.04x | MODERATE 65/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 414.61 | 98.37 | +1.54% | 1.49x | 13235 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.08875 | 87.47 | +0.56% | 1.51x | 8840 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03783 | 86.04 | +0.34% | 1.04x | 15948 | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD ⭐ | 173.8088 | 81.94 | +1.64% | 8.28x | 6198 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD ⭐ | 0.70863 | 79.56 | +0.39% | 1.10x | 40868 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XMR/USD, CC/USD, TAO/USD, DGAI/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
