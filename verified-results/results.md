# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T12:39:54.303236+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47106968555
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 38b447b0009ee7c30975dcd0210e8e13a2439fa2 (atomic ledger/results publication)
**Ledger generation:** 2860 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XAUT/USD | 3728.9 | 71.179 | 55.333 | +2.67% | +0.17% | 5.40x | 0.3 | 2026-12-03T12:39:52.584810+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PAXG/USD | 3731.33 | 68.695 | 74.654 | +2.81% | +0.04% | 0.38x | 0.0 | 2026-12-03T12:39:52.584810+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CT/USD | 0.1419 | 67.831 | 59.466 | +5.50% | +0.93% | 1.37x | 21.1 | 2026-12-03T12:39:52.584810+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XPL/USD | 0.04614 | 57.662 | 38.924 | +1.52% | +0.75% | 5.04x | 8.7 | 2026-12-03T12:39:52.584810+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 74.654 | 3731.33 | +0.04% | 0.38x |
| 2 | CT/USD | 59.466 | 0.1419 | +0.93% | 1.37x |
| 3 | XAUT/USD | 55.333 | 3728.9 | +0.17% | 5.40x |
| 4 | XPL/USD | 38.924 | 0.04614 | +0.75% | 5.04x |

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

- Persisted scans: 2860; predictions: 26055; observations: 1734688.
- Matured sampled outcomes across 1/6/24/48h: 72712; gap abstentions: 27157. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47106968555 · **Generation:** 2860 · **Legacy run:** 47106968555
**Main quote time:** 2026-12-03T12:39:54.303236+00:00 · **Legacy report time:** 2026-12-03T12:40:36.097237+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD | 3728.9 | 71.18 | +0.17% | 5.40x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | PAXG/USD | 3731.33 | 68.70 | +0.04% | 0.38x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 3 | CT/USD ⭐ | 0.1419 | 67.83 | +0.93% | 1.37x | STRONG 79/100 | VERY_HIGH 79/100 | Watch |
| 4 | XPL/USD ⭐ | 0.04614 | 57.66 | +0.75% | 5.04x | STRONG 94/100 | HIGH 60/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1426 | 76.39 | +1.50% | 1.48x | 2525 | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 2 | XPL/USD ⭐ | 0.04605 | 57.27 | +1.18% | 3.48x | 3722 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 3 | BAT/USD | 0.07091 | 25.82 | +1.22% | 1.06x | 2337 | WEAK 43/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CT/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
