# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T06:11:41.586965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50237049168
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e394c187b7cc4a621fb25cdd605c656f4aa213f6 (atomic ledger/results publication)
**Ledger generation:** 4562 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00828 | 76.183 | 64.644 | +3.89% | +1.22% | 1.54x | 24.2 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.15 | 75.270 | 61.375 | +1.02% | -0.22% | 4.47x | 1.6 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.56215 | 64.673 | 63.645 | +1.52% | -0.01% | 1.11x | 3.9 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2273 | 59.436 | 58.711 | +2.71% | +0.31% | 0.92x | 8.8 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 159.9571 | 59.199 | 56.535 | +0.53% | +0.48% | 1.03x | 4.4 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10297 | 58.410 | 56.866 | +0.89% | -0.65% | 1.48x | 8.8 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5605 | 58.349 | 57.244 | +0.45% | +0.07% | 1.07x | 1.8 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2569 | 57.280 | 61.513 | +1.22% | +0.07% | 0.54x | 4.0 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.279586 | 53.447 | 43.674 | +0.49% | -0.07% | 2.01x | 0.4 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.04231 | 51.419 | 54.452 | +3.85% | -1.40% | 1.40x | 18.8 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.116 | 50.701 | 49.402 | +0.43% | +0.26% | 1.00x | 17.3 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5743 | 49.919 | 42.421 | +0.83% | +0.05% | 1.72x | 1.7 | 2026-12-18T06:11:35.577866+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 64.644 | 0.00828 | +1.22% | 1.54x |
| 2 | LINK/USD | 63.645 | 7.56215 | -0.01% | 1.11x |
| 3 | NEAR/USD | 61.513 | 2.2569 | +0.07% | 0.54x |
| 4 | HYPE/USD | 61.375 | 63.15 | -0.22% | 4.47x |
| 5 | WLD/USD | 58.711 | 0.2273 | +0.31% | 0.92x |
| 6 | SUI/USD | 57.244 | 0.5605 | +0.07% | 1.07x |
| 7 | ALGO/USD | 56.866 | 0.10297 | -0.65% | 1.48x |
| 8 | TAO/USD | 56.535 | 159.9571 | +0.48% | 1.03x |
| 9 | STRK/USD | 54.452 | 0.04231 | -1.40% | 1.40x |
| 10 | ENA/USD | 49.402 | 0.116 | +0.26% | 1.00x |
| 11 | TRX/USD | 43.674 | 0.279586 | -0.07% | 2.01x |
| 12 | DOT/USD | 42.421 | 0.5743 | +0.05% | 1.72x |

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

- Persisted scans: 4562; predictions: 44613; observations: 2757137.
- Matured sampled outcomes across 1/6/24/48h: 133186; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50237049168 · **Generation:** 4562 · **Legacy run:** 50237049168
**Main quote time:** 2026-12-18T06:11:41.586965+00:00 · **Legacy report time:** 2026-12-18T06:12:09.787736+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00828 | 76.18 | +1.22% | 1.54x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 2 | HYPE/USD | 63.15 | 75.27 | -0.22% | 4.47x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.56215 | 64.67 | -0.01% | 1.11x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | WLD/USD | 0.2273 | 59.44 | +0.31% | 0.92x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD ⭐ | 159.9571 | 59.20 | +0.48% | 1.03x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.10297 | 58.41 | -0.65% | 1.48x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5605 | 58.35 | +0.07% | 1.07x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.2569 | 57.28 | +0.07% | 0.54x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.279586 | 53.45 | -0.07% | 2.01x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.04231 | 51.42 | -1.40% | 1.40x | WEAK 41/100 | VERY_HIGH 71/100 | Do nothing |
| 11 | ENA/USD | 0.116 | 50.70 | +0.26% | 1.00x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 12 | DOT/USD | 0.5743 | 49.92 | +0.05% | 1.72x | MODERATE 60/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00828 | 86.21 | +1.22% | 1.54x | 9761 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 159.9571 | 52.01 | +0.48% | 1.03x | 9665 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** MON/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
