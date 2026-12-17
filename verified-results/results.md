# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T15:21:09.140022+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50085695418
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 575ee57a348befab52827320128097b382775929 (atomic ledger/results publication)
**Ledger generation:** 4503 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.128676 | 111.208 | 97.359 | +6.83% | -0.16% | 2.46x | 5.3 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.52328 | 110.817 | 98.623 | +8.16% | -0.56% | 2.97x | 2.8 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1465.15 | 109.750 | 99.215 | +7.83% | -0.89% | 4.24x | 1.6 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.566 | 109.726 | 98.233 | +7.42% | -0.70% | 3.43x | 3.5 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.838e-06 | 104.573 | 89.833 | +5.64% | -0.05% | 4.57x | 7.8 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 160.2 | 104.521 | 92.603 | +5.94% | -0.62% | 8.67x | 8.0 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 57.24 | 103.471 | 94.071 | +5.71% | -0.40% | 2.14x | 1.7 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77055 | 102.069 | 90.546 | +5.16% | +0.02% | 2.14x | 1.2 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 9 | INJ/USD | 5.026 | 93.333 | 76.840 | +6.33% | +0.30% | 5.25x | 4.0 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 10 | NIGHT/USD | 0.03447 | 91.512 | 93.131 | +6.03% | +0.06% | 0.81x | 2.9 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XLM/USD | 0.12016 | 91.404 | 92.479 | +5.94% | -0.95% | 1.37x | 5.1 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5807 | 85.273 | 84.351 | +8.81% | +0.03% | 1.07x | 6.9 | 2026-12-17T15:21:01.064332+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.215 | 1465.15 | -0.89% | 4.24x |
| 2 | LINK/USD | 98.623 | 7.52328 | -0.56% | 2.97x |
| 3 | SUI/USD | 98.233 | 0.566 | -0.70% | 3.43x |
| 4 | ADA/USD | 97.359 | 0.128676 | -0.16% | 2.46x |
| 5 | SOL/USD | 94.071 | 57.24 | -0.40% | 2.14x |
| 6 | NIGHT/USD | 93.131 | 0.03447 | +0.06% | 0.81x |
| 7 | TAO/USD | 92.603 | 160.2 | -0.62% | 8.67x |
| 8 | XLM/USD | 92.479 | 0.12016 | -0.95% | 1.37x |
| 9 | XRP/USD | 90.546 | 0.77055 | +0.02% | 2.14x |
| 10 | PEPE/USD | 89.833 | 3.838e-06 | -0.05% | 4.57x |
| 11 | DOT/USD | 84.351 | 0.5807 | +0.03% | 1.07x |
| 12 | INJ/USD | 76.840 | 5.026 | +0.30% | 5.25x |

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

- Persisted scans: 4503; predictions: 43908; observations: 2721819.
- Matured sampled outcomes across 1/6/24/48h: 129926; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50085695418 · **Generation:** 4503 · **Legacy run:** 50085695418
**Main quote time:** 2026-12-17T15:21:09.140022+00:00 · **Legacy report time:** 2026-12-17T15:21:35.581726+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.128676 | 111.21 | -0.16% | 2.46x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 7.52328 | 110.82 | -0.56% | 2.97x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1465.15 | 109.75 | -0.89% | 4.24x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.566 | 109.73 | -0.70% | 3.43x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.838e-06 | 104.57 | -0.05% | 4.57x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 160.2 | 104.52 | -0.62% | 8.67x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 57.24 | 103.47 | -0.40% | 2.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.77055 | 102.07 | +0.02% | 2.14x | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | INJ/USD | 5.026 | 93.33 | +0.30% | 5.25x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 10 | NIGHT/USD | 0.03447 | 91.51 | +0.06% | 0.81x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | XLM/USD | 0.12016 | 91.40 | -0.95% | 1.37x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5807 | 85.27 | +0.03% | 1.07x | MODERATE 68/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
