# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T08:06:07.959432+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49084646720
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 15ec8b7a561af5864c913f704f852f7d770e9fcb (atomic ledger/results publication)
**Ledger generation:** 3985 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0007 | 94.645 | 81.315 | +5.66% | -0.33% | 3.40x | 3.0 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | KAS/USD | 0.02431 | 93.920 | 76.414 | +9.11% | +0.50% | 2.88x | 12.4 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 23.684 | 90.237 | 79.067 | +6.36% | -0.77% | 3.97x | 6.8 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.123 | 87.454 | 75.451 | +6.63% | -0.38% | 2.39x | 4.7 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ETH/USD | 1491.18 | 85.601 | 71.137 | +2.31% | -0.11% | 2.52x | 0.1 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79299 | 84.638 | 68.988 | +2.03% | +0.13% | 7.07x | 0.5 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEC/USD | 731.17 | 84.477 | 69.517 | +2.41% | -0.01% | 4.11x | 4.7 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.8 | 81.895 | 82.431 | +4.23% | -0.45% | 1.17x | 3.2 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 48562.5 | 79.199 | 69.104 | +2.02% | -0.05% | 2.03x | 0.0 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.536 | 74.994 | 69.618 | +2.54% | +0.12% | 1.48x | 6.3 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ICNT/USD | 0.3091 | 72.177 | 69.966 | +9.15% | +0.55% | 0.95x | 19.4 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | SOL/USD | 58.18 | 72.082 | 67.505 | +1.91% | -0.02% | 1.47x | 1.7 | 2026-12-13T08:05:59.665545+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.431 | 61.8 | -0.45% | 1.17x |
| 2 | UNI/USD | 81.315 | 4.0007 | -0.33% | 3.40x |
| 3 | VVV/USD | 79.067 | 23.684 | -0.77% | 3.97x |
| 4 | KAS/USD | 76.414 | 0.02431 | +0.50% | 2.88x |
| 5 | LIGHTER/USD | 75.451 | 2.123 | -0.38% | 2.39x |
| 6 | ETH/USD | 71.137 | 1491.18 | -0.11% | 2.52x |
| 7 | ICNT/USD | 69.966 | 0.3091 | +0.55% | 0.95x |
| 8 | NEAR/USD | 69.618 | 2.536 | +0.12% | 1.48x |
| 9 | ZEC/USD | 69.517 | 731.17 | -0.01% | 4.11x |
| 10 | XBT/USD | 69.104 | 48562.5 | -0.05% | 2.03x |
| 11 | XRP/USD | 68.988 | 0.79299 | +0.13% | 7.07x |
| 12 | SOL/USD | 67.505 | 58.18 | -0.02% | 1.47x |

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

- Persisted scans: 3985; predictions: 38048; observations: 2411326.
- Matured sampled outcomes across 1/6/24/48h: 111331; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 918 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49084646720 · **Generation:** 3985 · **Legacy run:** 49084646720
**Main quote time:** 2026-12-13T08:06:07.959432+00:00 · **Legacy report time:** 2026-12-13T08:06:47.773437+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.0007 | 94.64 | -0.33% | 3.40x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02431 | 93.92 | +0.50% | 2.88x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD | 23.684 | 90.24 | -0.77% | 3.97x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | LIGHTER/USD | 2.123 | 87.45 | -0.38% | 2.39x | STRONG 74/100 | HIGH 66/100 | Watch |
| 5 | ETH/USD | 1491.18 | 85.60 | -0.11% | 2.52x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79299 | 84.64 | +0.13% | 7.07x | STRONG 97/100 | HIGH 55/100 | Watch |
| 7 | ZEC/USD | 731.17 | 84.48 | -0.01% | 4.11x | STRONG 72/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 61.8 | 81.89 | -0.45% | 1.17x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 48562.5 | 79.20 | -0.05% | 2.03x | STRONG 70/100 | HIGH 61/100 | Watch |
| 10 | NEAR/USD ⭐ | 2.536 | 74.99 | +0.12% | 1.48x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | ICNT/USD | 0.3091 | 72.18 | +0.55% | 0.95x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 12 | SOL/USD | 58.18 | 72.08 | -0.02% | 1.47x | MODERATE 56/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02426 | 83.59 | +0.50% | 2.88x | 3938 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79296 | 83.24 | +0.13% | 7.07x | 15208 | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5375 | 73.65 | +0.12% | 1.48x | 9597 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** KAS/USD, XRP/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
