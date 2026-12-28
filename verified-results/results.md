# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T12:47:25.434341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52296820998
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b2918bdb1c61d45667bd5bbb5f108f09a7e5368 (atomic ledger/results publication)
**Ledger generation:** 5670 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.10161 | 62.984 | 37.412 | +0.35% | +2.11% | 4.22x | 5.5 | 2026-12-28T12:47:22.845671+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00037711 | 55.207 | 56.472 | +6.65% | +0.06% | 0.84x | 39.4 | 2026-12-28T12:47:22.845671+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | VVV/USD | 32.675 | 54.298 | 54.906 | +1.52% | +0.51% | 0.69x | 8.6 | 2026-12-28T12:47:22.845671+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10397 | 48.275 | 50.850 | +1.72% | -1.00% | 1.24x | 9.6 | 2026-12-28T12:47:22.845671+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04508 | 45.362 | 48.461 | +2.34% | -0.38% | 0.88x | 2.2 | 2026-12-28T12:47:22.845671+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | AKE/USD | 56.472 | 0.00037711 | +0.06% | 0.84x |
| 2 | VVV/USD | 54.906 | 32.675 | +0.51% | 0.69x |
| 3 | ALGO/USD | 50.850 | 0.10397 | -1.00% | 1.24x |
| 4 | SKY/USD | 48.461 | 0.04508 | -0.38% | 0.88x |
| 5 | CAP/USD | 37.412 | 0.10161 | +2.11% | 4.22x |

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

- Persisted scans: 5670; predictions: 54444; observations: 3423985.
- Matured sampled outcomes across 1/6/24/48h: 166105; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52296820998 · **Generation:** 5670 · **Legacy run:** 52296820998
**Main quote time:** 2026-12-28T12:47:25.434341+00:00 · **Legacy report time:** 2026-12-28T12:47:59.648715+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.10161 | 62.98 | +2.11% | 4.22x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD | 0.00037711 | 55.21 | +0.06% | 0.84x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 3 | VVV/USD | 32.675 | 54.30 | +0.51% | 0.69x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD | 0.10397 | 48.27 | -1.00% | 1.24x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | SKY/USD | 0.04508 | 45.36 | -0.38% | 0.88x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.4012 | 77.97 | +0.21% | 2.46x | 3087 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | CAP/USD ⭐ | 0.102099 | 53.87 | +2.11% | 4.22x | 5985 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
