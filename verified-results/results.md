# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T21:24:35.117647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48407808840
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e8abe9ba4ef958e95d629db96896869a6f44c6ad (atomic ledger/results publication)
**Ledger generation:** 3591 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1506.7 | 104.907 | 93.083 | +5.48% | +0.24% | 2.06x | 0.6 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.85 | 96.861 | 95.860 | +5.95% | +0.06% | 1.07x | 1.6 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81351 | 93.467 | 77.071 | +3.17% | +0.28% | 3.52x | 0.2 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 50162.9 | 92.526 | 97.456 | +6.07% | +0.17% | 0.42x | 0.0 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07847 | 90.076 | 79.489 | +11.54% | +0.32% | 1.90x | 20.5 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.130003 | 82.177 | 66.001 | +1.95% | +0.24% | 2.51x | 5.2 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PAXG/USD | 3807.91 | 81.269 | 67.431 | +2.11% | -0.23% | 2.55x | 1.5 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.9 | 78.347 | 80.231 | +3.72% | +0.15% | 0.74x | 1.6 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | VVV/USD | 23.962 | 73.389 | 71.133 | +4.20% | +1.13% | 0.66x | 7.9 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.4347 | 72.861 | 68.880 | +2.32% | +0.32% | 1.24x | 4.7 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 11 | AERO/USD | 0.3315 | 71.176 | 70.482 | +6.28% | +0.67% | 0.74x | 15.1 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0489666 | 56.556 | 61.173 | +0.91% | -0.11% | 0.59x | 0.4 | 2026-12-09T21:24:26.212087+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 97.456 | 50162.9 | +0.17% | 0.42x |
| 2 | HYPE/USD | 95.860 | 62.85 | +0.06% | 1.07x |
| 3 | ETH/USD | 93.083 | 1506.7 | +0.24% | 2.06x |
| 4 | SOL/USD | 80.231 | 61.9 | +0.15% | 0.74x |
| 5 | TRUST/USD | 79.489 | 0.07847 | +0.32% | 1.90x |
| 6 | XRP/USD | 77.071 | 0.81351 | +0.28% | 3.52x |
| 7 | VVV/USD | 71.133 | 23.962 | +1.13% | 0.66x |
| 8 | AERO/USD | 70.482 | 0.3315 | +0.67% | 0.74x |
| 9 | LINK/USD | 68.880 | 7.4347 | +0.32% | 1.24x |
| 10 | PAXG/USD | 67.431 | 3807.91 | -0.23% | 2.55x |
| 11 | ADA/USD | 66.001 | 0.130003 | +0.24% | 2.51x |
| 12 | XDG/USD | 61.173 | 0.0489666 | -0.11% | 0.59x |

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

- Persisted scans: 3591; predictions: 33820; observations: 2175984.
- Matured sampled outcomes across 1/6/24/48h: 94915; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48407808840 · **Generation:** 3591 · **Legacy run:** 48407808840
**Main quote time:** 2026-12-09T21:24:35.117647+00:00 · **Legacy report time:** 2026-12-09T21:25:02.178710+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1506.7 | 104.91 | +0.24% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.85 | 96.86 | +0.06% | 1.07x | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD ⭐ | 0.81351 | 93.47 | +0.28% | 3.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD | 50162.9 | 92.53 | +0.17% | 0.42x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUST/USD ⭐ | 0.07847 | 90.08 | +0.32% | 1.90x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 6 | ADA/USD | 0.130003 | 82.18 | +0.24% | 2.51x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | PAXG/USD | 3807.91 | 81.27 | -0.23% | 2.55x | STRONG 71/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 61.9 | 78.35 | +0.15% | 0.74x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | VVV/USD | 23.962 | 73.39 | +1.13% | 0.66x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.4347 | 72.86 | +0.32% | 1.24x | STRONG 71/100 | HIGH 62/100 | Watch |
| 11 | AERO/USD | 0.3315 | 71.18 | +0.67% | 0.74x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 12 | XDG/USD | 0.0489666 | 56.56 | -0.11% | 0.59x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1506.76 | 100.00 | +0.24% | 2.06x | 54391 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81342 | 98.50 | +0.28% | 3.52x | 33997 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.84 | 94.10 | +0.06% | 1.07x | 17431 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07778 | 83.34 | +0.32% | 1.90x | 15529 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 5 | DGAI/USD | 0.7654 | 78.65 | +0.63% | 1.14x | 40359 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 6 | NIL/USD | 0.041 | 74.19 | +0.49% | 1.95x | 2391 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ETH/USD, HYPE/USD, XRP/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
