# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T08:27:02.672278+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51544232264
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3a66aad41c66a97e97418828725c601a4f4417f (atomic ledger/results publication)
**Ledger generation:** 5254 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.18 | 82.391 | 66.238 | +1.72% | +0.40% | 2.41x | 1.7 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.2555 | 81.766 | 64.154 | +1.91% | +0.52% | 3.07x | 8.4 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0504627 | 81.240 | 64.962 | +1.46% | +0.26% | 4.28x | 0.5 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 48076.4 | 80.710 | 70.951 | +2.28% | +0.25% | 1.85x | 0.0 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.002919 | 76.813 | 68.497 | +4.55% | +0.31% | 1.68x | 10.3 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.79249 | 74.968 | 71.157 | +2.35% | -0.03% | 1.40x | 0.6 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 33.542 | 74.005 | 73.912 | +3.52% | +0.79% | 0.61x | 8.6 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 728.08 | 73.328 | 68.540 | +2.30% | +0.34% | 1.31x | 5.1 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1562.19 | 72.226 | 71.450 | +2.47% | +0.15% | 1.00x | 1.7 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03777 | 71.351 | 66.757 | +3.65% | +0.45% | 1.23x | 2.6 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CC/USD | 0.08235 | 65.269 | 62.348 | +4.24% | -0.10% | 1.34x | 6.1 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.41 | 60.885 | 67.431 | +1.88% | +0.23% | 0.23x | 1.4 | 2026-12-24T08:26:53.815879+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.912 | 33.542 | +0.79% | 0.61x |
| 2 | ETH/USD | 71.450 | 1562.19 | +0.15% | 1.00x |
| 3 | XRP/USD | 71.157 | 0.79249 | -0.03% | 1.40x |
| 4 | XBT/USD | 70.951 | 48076.4 | +0.25% | 1.85x |
| 5 | ZEC/USD | 68.540 | 728.08 | +0.34% | 1.31x |
| 6 | PUMP/USD | 68.497 | 0.002919 | +0.31% | 1.68x |
| 7 | HYPE/USD | 67.431 | 69.41 | +0.23% | 0.23x |
| 8 | NIGHT/USD | 66.757 | 0.03777 | +0.45% | 1.23x |
| 9 | SOL/USD | 66.238 | 60.18 | +0.40% | 2.41x |
| 10 | XDG/USD | 64.962 | 0.0504627 | +0.26% | 4.28x |
| 11 | NEAR/USD | 64.154 | 2.2555 | +0.52% | 3.07x |
| 12 | CC/USD | 62.348 | 0.08235 | -0.10% | 1.34x |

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

- Persisted scans: 5254; predictions: 50790; observations: 3172975.
- Matured sampled outcomes across 1/6/24/48h: 149986; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51544232264 · **Generation:** 5254 · **Legacy run:** 51544232264
**Main quote time:** 2026-12-24T08:27:02.672278+00:00 · **Legacy report time:** 2026-12-24T08:27:48.446581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.18 | 82.39 | +0.40% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.2555 | 81.77 | +0.52% | 3.07x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0504627 | 81.24 | +0.26% | 4.28x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48076.4 | 80.71 | +0.25% | 1.85x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.002919 | 76.81 | +0.31% | 1.68x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 6 | XRP/USD | 0.79249 | 74.97 | -0.03% | 1.40x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 33.542 | 74.01 | +0.79% | 0.61x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD ⭐ | 728.08 | 73.33 | +0.34% | 1.31x | STRONG 92/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD ⭐ | 1562.19 | 72.23 | +0.15% | 1.00x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | NIGHT/USD ⭐ | 0.03777 | 71.35 | +0.45% | 1.23x | STRONG 81/100 | HIGH 62/100 | Watch |
| 11 | CC/USD | 0.08235 | 65.27 | -0.10% | 1.34x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 12 | HYPE/USD | 69.41 | 60.89 | +0.23% | 0.23x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03779 | 85.97 | +0.45% | 1.23x | 15241 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002921 | 81.97 | +0.31% | 1.68x | 5785 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47993 | 81.34 | +0.25% | 1.85x | 138581 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1560.44 | 78.02 | +0.15% | 1.00x | 44466 | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 728 | 76.74 | +0.34% | 1.31x | 36957 | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 60.13 | 75.21 | +0.40% | 2.41x | 30026 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | INJ/USD | 5.191 | 72.24 | +0.19% | 1.61x | 2439 | STRONG 71/100 | HIGH 60/100 | Watch |
| 8 | LIGHTER/USD | 2.395 | 72.16 | +0.46% | 1.15x | 2627 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SOL/USD, XBT/USD, PUMP/USD, ZEC/USD, ETH/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
