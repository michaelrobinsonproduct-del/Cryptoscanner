# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T20:20:50.987180+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53031575697
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3fa5ffbd1210c48d8ab9be86d56b4a8aba551325 (atomic ledger/results publication)
**Ledger generation:** 6083 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.68 | 92.362 | 99.292 | +6.82% | -0.07% | 0.34x | 1.4 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.09939 | 89.749 | 69.312 | +2.12% | +1.09% | 2.74x | 1.0 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 1029.27 | 88.304 | 91.746 | +5.74% | +0.20% | 0.56x | 6.9 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07492 | 65.547 | 60.983 | +1.81% | +0.12% | 1.40x | 13.3 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003618 | 62.796 | 73.084 | +3.91% | -0.90% | 0.42x | 11.1 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3554.35 | 47.560 | 50.015 | +1.35% | +0.03% | 0.74x | 1.3 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72831 | 44.400 | 38.238 | +1.62% | +1.38% | 0.93x | 35.6 | 2026-12-31T20:20:45.347204+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.292 | 70.68 | -0.07% | 0.34x |
| 2 | ZEC/USD | 91.746 | 1029.27 | +0.20% | 0.56x |
| 3 | PUMP/USD | 73.084 | 0.003618 | -0.90% | 0.42x |
| 4 | CC/USD | 69.312 | 0.09939 | +1.09% | 2.74x |
| 5 | STRK/USD | 60.983 | 0.07492 | +0.12% | 1.40x |
| 6 | PAXG/USD | 50.015 | 3554.35 | +0.03% | 0.74x |
| 7 | DGAI/USD | 38.238 | 0.72831 | +1.38% | 0.93x |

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

- Persisted scans: 6083; predictions: 58978; observations: 3673761.
- Matured sampled outcomes across 1/6/24/48h: 182093; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1303 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53031575697 · **Generation:** 6083 · **Legacy run:** 53031575697
**Main quote time:** 2026-12-31T20:20:50.987180+00:00 · **Legacy report time:** 2026-12-31T20:21:43.552328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.68 | 92.36 | -0.07% | 0.34x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD ⭐ | 0.09939 | 89.75 | +1.09% | 2.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 1029.27 | 88.30 | +0.20% | 0.56x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD ⭐ | 0.07492 | 65.55 | +0.12% | 1.40x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD | 0.003618 | 62.80 | -0.90% | 0.42x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PAXG/USD | 3554.35 | 47.56 | +0.03% | 0.74x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 7 | DGAI/USD | 0.72831 | 44.40 | +1.38% | 0.93x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0996 | 84.19 | +1.09% | 2.74x | 21304 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07498 | 61.61 | +0.12% | 1.40x | 19721 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
