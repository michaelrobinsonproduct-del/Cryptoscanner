# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T10:06:34.970074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48960230981
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce261147ae2ecfd0de6b97a6b4e3d285bc8c9590 (atomic ledger/results publication)
**Ledger generation:** 3889 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1327 | 82.693 | 68.815 | +11.05% | -0.22% | 4.19x | 15.1 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ZEC/USD | 743.85 | 74.839 | 79.796 | +3.75% | +0.06% | 0.47x | 3.0 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0991 | 72.620 | 55.594 | +2.91% | +0.41% | 4.89x | 20.2 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 60.16 | 69.621 | 58.265 | +0.59% | +0.23% | 2.02x | 1.7 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5807 | 66.571 | 51.743 | +0.61% | -0.03% | 3.62x | 1.7 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRX/USD | 0.270241 | 62.221 | 47.191 | +0.97% | +0.01% | 3.33x | 0.9 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 57.89 | 61.616 | 61.467 | +1.05% | +0.24% | 0.89x | 1.7 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.827 | 60.971 | 55.908 | +2.59% | +0.07% | 1.47x | 5.2 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 47663.2 | 58.448 | 65.885 | +1.56% | +0.06% | 0.22x | 0.0 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.08541 | 57.884 | 58.717 | +4.36% | +0.75% | 0.54x | 15.2 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77952 | 56.553 | 59.846 | +0.70% | +0.22% | 0.56x | 0.1 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VVV/USD | 22.428 | 55.907 | 56.461 | +2.57% | +0.65% | 0.62x | 13.4 | 2026-12-12T10:06:27.079412+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 79.796 | 743.85 | +0.06% | 0.47x |
| 2 | PONS/USD | 68.815 | 0.1327 | -0.22% | 4.19x |
| 3 | XBT/USD | 65.885 | 47663.2 | +0.06% | 0.22x |
| 4 | SOL/USD | 61.467 | 57.89 | +0.24% | 0.89x |
| 5 | XRP/USD | 59.846 | 0.77952 | +0.22% | 0.56x |
| 6 | TRUST/USD | 58.717 | 0.08541 | +0.75% | 0.54x |
| 7 | HYPE/USD | 58.265 | 60.16 | +0.23% | 2.02x |
| 8 | VVV/USD | 56.461 | 22.428 | +0.65% | 0.62x |
| 9 | AVAX/USD | 55.908 | 5.827 | +0.07% | 1.47x |
| 10 | ENA/USD | 55.594 | 0.0991 | +0.41% | 4.89x |
| 11 | SUI/USD | 51.743 | 0.5807 | -0.03% | 3.62x |
| 12 | TRX/USD | 47.191 | 0.270241 | +0.01% | 3.33x |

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

- Persisted scans: 3889; predictions: 36905; observations: 2353574.
- Matured sampled outcomes across 1/6/24/48h: 106778; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 804 (sampled only; not a success-rate estimate).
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

**Writer:** 48960230981 · **Generation:** 3889 · **Legacy run:** 48960230981
**Main quote time:** 2026-12-12T10:06:34.970074+00:00 · **Legacy report time:** 2026-12-12T10:07:28.296605+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1327 | 82.69 | -0.22% | 4.19x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 2 | ZEC/USD | 743.85 | 74.84 | +0.06% | 0.47x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 3 | ENA/USD ⭐ | 0.0991 | 72.62 | +0.41% | 4.89x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 60.16 | 69.62 | +0.23% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5807 | 66.57 | -0.03% | 3.62x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | TRX/USD | 0.270241 | 62.22 | +0.01% | 3.33x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 57.89 | 61.62 | +0.24% | 0.89x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.827 | 60.97 | +0.07% | 1.47x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD | 47663.2 | 58.45 | +0.06% | 0.22x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRUST/USD | 0.08541 | 57.88 | +0.75% | 0.54x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 11 | XRP/USD | 0.77952 | 56.55 | +0.22% | 0.56x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | VVV/USD | 22.428 | 55.91 | +0.65% | 0.62x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0991 | 75.26 | +0.41% | 4.89x | 3800 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | AVAX/USD ⭐ | 5.827 | 66.06 | +0.07% | 1.47x | 4098 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.11 | 56.14 | +0.23% | 2.02x | 10492 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, HYPE/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
