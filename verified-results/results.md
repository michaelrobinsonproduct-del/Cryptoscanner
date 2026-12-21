# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T03:27:03.669031+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50720358544
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a566e0227a17b072973bd0476c625374fd51219 (atomic ledger/results publication)
**Ledger generation:** 4841 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05433 | 77.399 | 52.650 | +0.91% | +1.95% | 11.02x | 12.9 | 2026-12-21T03:26:58.884549+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.19239 | 76.199 | 60.703 | +2.31% | +0.10% | 3.49x | 9.9 | 2026-12-21T03:26:58.884549+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.66 | 65.387 | 58.314 | +0.68% | +0.06% | 1.68x | 3.0 | 2026-12-21T03:26:58.884549+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00817 | 47.972 | 39.632 | +1.74% | +0.00% | 1.83x | 12.2 | 2026-12-21T03:26:58.884549+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 5 | DCR/USD | 7.511 | 26.831 | 34.453 | +0.91% | -0.24% | 0.36x | 5.3 | 2026-12-21T03:26:58.884549+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 60.703 | 0.19239 | +0.10% | 3.49x |
| 2 | HYPE/USD | 58.314 | 67.66 | +0.06% | 1.68x |
| 3 | STRK/USD | 52.650 | 0.05433 | +1.95% | 11.02x |
| 4 | MON/USD | 39.632 | 0.00817 | +0.00% | 1.83x |
| 5 | DCR/USD | 34.453 | 7.511 | -0.24% | 0.36x |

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

- Persisted scans: 4841; predictions: 47557; observations: 2925085.
- Matured sampled outcomes across 1/6/24/48h: 140588; gap abstentions: 46529. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50720358544 · **Generation:** 4841 · **Legacy run:** 50720358544
**Main quote time:** 2026-12-21T03:27:03.669031+00:00 · **Legacy report time:** 2026-12-21T03:27:41.777863+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05433 | 77.40 | +1.95% | 11.02x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.19239 | 76.20 | +0.10% | 3.49x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 67.66 | 65.39 | +0.06% | 1.68x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00817 | 47.97 | +0.00% | 1.83x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 5 | DCR/USD | 7.511 | 26.83 | -0.24% | 0.36x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.19183 | 66.10 | +0.10% | 3.49x | 14681 | STRONG 83/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05433 | 60.40 | +1.95% | 11.02x | 9760 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 67.67 | 54.41 | +0.06% | 1.68x | 8924 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | AKE/USD | 0.00040164 | 42.53 | +0.48% | 1.20x | 5380 | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** STRK/USD, ONDO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
