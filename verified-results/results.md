# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T22:10:38.923980+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51854759077
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e58964b7b1dfe02fe8eb86bfeea15224d3a870f0 (atomic ledger/results publication)
**Ledger generation:** 5415 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 415.61 | 96.540 | 93.374 | +8.19% | +1.92% | 0.36x | 13.3 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ETH/USD | 1599.49 | 92.675 | 71.844 | +2.50% | +1.17% | 2.74x | 1.4 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.13137 | 87.762 | 66.558 | +10.79% | +1.24% | 9.11x | 27.5 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ZEC/USD | 827.77 | 81.627 | 67.806 | +2.43% | +2.06% | 1.35x | 8.3 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.70806 | 78.907 | 80.293 | +7.57% | -0.19% | 0.96x | 16.3 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XBT/USD | 50115.9 | 78.594 | 68.208 | +1.90% | +1.03% | 1.52x | 0.1 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CAP/USD | 0.106213 | 74.633 | 82.609 | +10.81% | -0.35% | 0.38x | 0.8 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 61.67 | 72.269 | 59.680 | +0.78% | +0.90% | 1.81x | 1.6 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | CC/USD | 0.08653 | 70.307 | 72.454 | +4.88% | +0.12% | 0.73x | 1.2 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03778 | 66.004 | 65.385 | +4.05% | +0.72% | 0.70x | 2.6 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.82186 | 63.580 | 64.803 | +1.41% | +0.77% | 0.49x | 0.1 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.050466 | 61.236 | 57.393 | +0.58% | +0.81% | 0.98x | 3.3 | 2026-12-25T22:10:30.048465+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.374 | 415.61 | +1.92% | 0.36x |
| 2 | CAP/USD | 82.609 | 0.106213 | -0.35% | 0.38x |
| 3 | DGAI/USD | 80.293 | 0.70806 | -0.19% | 0.96x |
| 4 | CC/USD | 72.454 | 0.08653 | +0.12% | 0.73x |
| 5 | ETH/USD | 71.844 | 1599.49 | +1.17% | 2.74x |
| 6 | XBT/USD | 68.208 | 50115.9 | +1.03% | 1.52x |
| 7 | ZEC/USD | 67.806 | 827.77 | +2.06% | 1.35x |
| 8 | USELESS/USD | 66.558 | 0.13137 | +1.24% | 9.11x |
| 9 | NIGHT/USD | 65.385 | 0.03778 | +0.72% | 0.70x |
| 10 | XRP/USD | 64.803 | 0.82186 | +0.77% | 0.49x |
| 11 | SOL/USD | 59.680 | 61.67 | +0.90% | 1.81x |
| 12 | XDG/USD | 57.393 | 0.050466 | +0.81% | 0.98x |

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

- Persisted scans: 5415; predictions: 52651; observations: 3270055.
- Matured sampled outcomes across 1/6/24/48h: 157219; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51854759077 · **Generation:** 5415 · **Legacy run:** 51854759077
**Main quote time:** 2026-12-25T22:10:38.923980+00:00 · **Legacy report time:** 2026-12-25T22:11:00.134784+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 415.61 | 96.54 | +1.92% | 0.36x | STRONG 73/100 | VERY_HIGH 76/100 | Watch |
| 2 | ETH/USD ⭐ | 1599.49 | 92.68 | +1.17% | 2.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.13137 | 87.76 | +1.24% | 9.11x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 4 | ZEC/USD ⭐ | 827.77 | 81.63 | +2.06% | 1.35x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | DGAI/USD | 0.70806 | 78.91 | -0.19% | 0.96x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 6 | XBT/USD ⭐ | 50115.9 | 78.59 | +1.03% | 1.52x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 7 | CAP/USD | 0.106213 | 74.63 | -0.35% | 0.38x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 61.67 | 72.27 | +0.90% | 1.81x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.08653 | 70.31 | +0.12% | 0.73x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | NIGHT/USD | 0.03778 | 66.00 | +0.72% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.82186 | 63.58 | +0.77% | 0.49x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.050466 | 61.24 | +0.81% | 0.98x | MODERATE 61/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1599.41 | 92.32 | +1.17% | 2.74x | 44905 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD | 2.688 | 89.63 | +2.81% | 4.05x | 3626 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.13137 | 84.91 | +1.24% | 9.11x | 3299 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 4 | XBT/USD ⭐ | 50084.9 | 79.15 | +1.03% | 1.52x | 162313 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 827.69 | 73.57 | +2.06% | 1.35x | 35729 | STRONG 87/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ETH/USD, USELESS/USD, ZEC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
