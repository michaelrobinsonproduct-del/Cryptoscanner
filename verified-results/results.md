# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T01:36:41.525770+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50707824888
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4315c6ed1e9369fa05304dd1d65b227323d882db (atomic ledger/results publication)
**Ledger generation:** 4833 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10833 | 67.841 | 62.881 | +1.92% | -0.87% | 1.93x | 11.1 | 2026-12-21T01:36:38.796188+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 2 | MON/USD | 0.00815 | 35.968 | 31.538 | +1.49% | +0.49% | 1.20x | 24.6 | 2026-12-21T01:36:38.796188+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.7916 | 25.650 | 32.940 | +0.63% | +0.06% | 0.24x | 11.1 | 2026-12-21T01:36:38.796188+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 4 | TRUST/USD | 0.08015 | 21.486 | 28.419 | +0.30% | -1.21% | 0.91x | 18.7 | 2026-12-21T01:36:38.796188+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 62.881 | 0.10833 | -0.87% | 1.93x |
| 2 | PIEVERSE/USD | 32.940 | 3.7916 | +0.06% | 0.24x |
| 3 | MON/USD | 31.538 | 0.00815 | +0.49% | 1.20x |
| 4 | TRUST/USD | 28.419 | 0.08015 | -1.21% | 0.91x |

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

- Persisted scans: 4833; predictions: 47513; observations: 2920253.
- Matured sampled outcomes across 1/6/24/48h: 140562; gap abstentions: 46301. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50707824888 · **Generation:** 4833 · **Legacy run:** 50707824888
**Main quote time:** 2026-12-21T01:36:41.525770+00:00 · **Legacy report time:** 2026-12-21T01:37:08.925387+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10833 | 67.84 | -0.87% | 1.93x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 2 | MON/USD ⭐ | 0.00815 | 35.97 | +0.49% | 1.20x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 3 | PIEVERSE/USD | 3.7916 | 25.65 | +0.06% | 0.24x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 4 | TRUST/USD | 0.08015 | 21.49 | -1.21% | 0.91x | WEAK 11/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00813 | 38.30 | +0.49% | 1.20x | 2288 | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
