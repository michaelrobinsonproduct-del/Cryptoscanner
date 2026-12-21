# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T04:27:52.016028+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50727255931
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b5d1275bc214542b556166aebc906fc11781b61b (atomic ledger/results publication)
**Ledger generation:** 4845 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05525 | 67.822 | 59.663 | +2.62% | -1.37% | 3.20x | 23.5 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 2.3266 | 61.105 | 48.663 | +0.34% | +0.44% | 2.03x | 4.7 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.62 | 57.040 | 57.894 | +0.62% | +0.03% | 0.90x | 3.0 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1564 | 52.783 | 40.025 | +2.09% | +2.02% | 1.26x | 12.9 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 5 | AKE/USD | 0.0004017 | 41.665 | 25.479 | +1.44% | +0.24% | 4.00x | 33.1 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1257 | 40.276 | 44.828 | +0.48% | +0.32% | 0.39x | 7.9 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DCR/USD | 7.502 | 30.320 | 35.594 | +0.79% | -0.23% | 0.59x | 1.3 | 2026-12-21T04:27:46.701441+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 59.663 | 0.05525 | -1.37% | 3.20x |
| 2 | HYPE/USD | 57.894 | 67.62 | +0.03% | 0.90x |
| 3 | NEAR/USD | 48.663 | 2.3266 | +0.44% | 2.03x |
| 4 | ENA/USD | 44.828 | 0.1257 | +0.32% | 0.39x |
| 5 | PONS/USD | 40.025 | 0.1564 | +2.02% | 1.26x |
| 6 | DCR/USD | 35.594 | 7.502 | -0.23% | 0.59x |
| 7 | AKE/USD | 25.479 | 0.0004017 | +0.24% | 4.00x |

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

- Persisted scans: 4845; predictions: 47579; observations: 2927501.
- Matured sampled outcomes across 1/6/24/48h: 140615; gap abstentions: 46653. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50727255931 · **Generation:** 4845 · **Legacy run:** 50727255931
**Main quote time:** 2026-12-21T04:27:52.016028+00:00 · **Legacy report time:** 2026-12-21T04:28:32.819198+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05525 | 67.82 | -1.37% | 3.20x | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | NEAR/USD ⭐ | 2.3266 | 61.10 | +0.44% | 2.03x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 67.62 | 57.04 | +0.03% | 0.90x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 4 | PONS/USD | 0.1564 | 52.78 | +2.02% | 1.26x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 5 | AKE/USD ⭐ | 0.0004017 | 41.66 | +0.24% | 4.00x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 6 | ENA/USD | 0.1257 | 40.28 | +0.32% | 0.39x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | DCR/USD | 7.502 | 30.32 | -0.23% | 0.59x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02904 | 74.36 | +0.83% | 1.00x | 3335 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.331 | 49.72 | +0.44% | 2.03x | 8685 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.0004017 | 49.19 | +0.24% | 4.00x | 5457 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** NEAR/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
