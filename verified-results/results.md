# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:37:17.066453+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52380226497
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41415ccdbf2808b223030c405b4f6f4eaeae4bb2 (atomic ledger/results publication)
**Ledger generation:** 5707 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10517 | 74.853 | 57.850 | +2.90% | +0.40% | 9.49x | 11.4 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00929 | 68.531 | 68.749 | +5.81% | -0.96% | 1.46x | 21.5 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZEC/USD | 808.91 | 66.447 | 64.640 | +1.74% | -0.30% | 1.33x | 5.1 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.3694 | 48.333 | 46.431 | +1.88% | +0.21% | 1.08x | 5.1 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.7157 | 40.337 | 39.143 | +0.39% | -0.16% | 1.20x | 13.8 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03945 | 31.742 | 40.486 | +0.69% | -0.86% | 0.55x | 15.2 | 2026-12-28T20:37:13.045421+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.749 | 0.00929 | -0.96% | 1.46x |
| 2 | ZEC/USD | 64.640 | 808.91 | -0.30% | 1.33x |
| 3 | ALGO/USD | 57.850 | 0.10517 | +0.40% | 9.49x |
| 4 | PEARL/USD | 46.431 | 1.3694 | +0.21% | 1.08x |
| 5 | NIGHT/USD | 40.486 | 0.03945 | -0.86% | 0.55x |
| 6 | DGAI/USD | 39.143 | 0.7157 | -0.16% | 1.20x |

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

- Persisted scans: 5707; predictions: 54692; observations: 3446363.
- Matured sampled outcomes across 1/6/24/48h: 167045; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52380226497 · **Generation:** 5707 · **Legacy run:** 52380226497
**Main quote time:** 2026-12-28T20:37:17.066453+00:00 · **Legacy report time:** 2026-12-28T20:37:49.974789+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10517 | 74.85 | +0.40% | 9.49x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD | 0.00929 | 68.53 | -0.96% | 1.46x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZEC/USD | 808.91 | 66.45 | -0.30% | 1.33x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.3694 | 48.33 | +0.21% | 1.08x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | DGAI/USD | 0.7157 | 40.34 | -0.16% | 1.20x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | NIGHT/USD | 0.03945 | 31.74 | -0.86% | 0.55x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10517 | 73.91 | +0.40% | 9.49x | 6157 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.3694 | 49.05 | +0.21% | 1.08x | 12234 | STRONG 70/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
