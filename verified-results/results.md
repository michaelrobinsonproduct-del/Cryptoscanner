# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T09:13:51.123155+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50766044241
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a106f3372ddcbb968d461bb9fbb1ea83de45da63 (atomic ledger/results publication)
**Ledger generation:** 4866 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.0842 | 65.507 | 64.728 | +5.37% | +0.17% | 0.99x | 16.7 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | UNI/USD | 4.4303 | 59.115 | 41.214 | +0.51% | +0.58% | 8.14x | 4.7 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | INJ/USD | 5.041 | 52.967 | 53.178 | +2.88% | -0.44% | 1.20x | 6.0 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8298 | 51.776 | 39.564 | +1.65% | -0.56% | 2.98x | 11.0 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | DCR/USD | 7.48 | 25.877 | 34.340 | +0.50% | +0.05% | 0.13x | 1.3 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00040227 | 25.840 | 24.398 | +1.59% | +0.16% | 1.06x | 37.6 | 2026-12-21T09:13:47.422037+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 64.728 | 0.0842 | +0.17% | 0.99x |
| 2 | INJ/USD | 53.178 | 5.041 | -0.44% | 1.20x |
| 3 | UNI/USD | 41.214 | 4.4303 | +0.58% | 8.14x |
| 4 | PIEVERSE/USD | 39.564 | 3.8298 | -0.56% | 2.98x |
| 5 | DCR/USD | 34.340 | 7.48 | +0.05% | 0.13x |
| 6 | AKE/USD | 24.398 | 0.00040227 | +0.16% | 1.06x |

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

- Persisted scans: 4866; predictions: 47705; observations: 2940184.
- Matured sampled outcomes across 1/6/24/48h: 140767; gap abstentions: 47072. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50766044241 · **Generation:** 4866 · **Legacy run:** 50766044241
**Main quote time:** 2026-12-21T09:13:51.123155+00:00 · **Legacy report time:** 2026-12-21T09:14:37.157447+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.0842 | 65.51 | +0.17% | 0.99x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 2 | UNI/USD ⭐ | 4.4303 | 59.11 | +0.58% | 8.14x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | INJ/USD | 5.041 | 52.97 | -0.44% | 1.20x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 4 | PIEVERSE/USD | 3.8298 | 51.78 | -0.56% | 2.98x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 5 | DCR/USD | 7.48 | 25.88 | +0.05% | 0.13x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | AKE/USD ⭐ | 0.00040227 | 25.84 | +0.16% | 1.06x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02873 | 83.92 | +5.56% | 1.96x | 3810 | STRONG 72/100 | VERY_HIGH 82/100 | Watch |
| 2 | UNI/USD ⭐ | 4.426 | 47.30 | +0.58% | 8.14x | 4900 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.00040227 | 43.06 | +0.16% | 1.06x | 5960 | WEAK 42/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** UNI/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
