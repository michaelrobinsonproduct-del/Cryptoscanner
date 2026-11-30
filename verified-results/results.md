# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:31:29.445236+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46527620996
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3e5de5aa08cf32e2ae3f383a3d5b8c09160ee584 (atomic ledger/results publication)
**Ledger generation:** 2502 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 821.24 | 107.707 | 98.356 | +9.44% | +1.94% | 0.96x | 3.3 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | DRV/USD | 0.39349 | 90.703 | 62.952 | +6.03% | +2.77% | 2.39x | 28.5 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.0328 | 89.857 | 72.331 | +2.66% | +0.51% | 10.78x | 2.6 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | RE/USD | 0.22198 | 88.611 | 70.216 | +11.86% | +0.68% | 3.64x | 18.5 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0584535 | 81.276 | 66.635 | +1.77% | -0.07% | 11.41x | 0.2 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.32 | 75.960 | 58.921 | +0.67% | +0.41% | 5.56x | 1.5 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 71.52 | 70.706 | 56.264 | +0.28% | -0.11% | 2.92x | 1.4 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002715 | 68.188 | 53.372 | +1.99% | -0.04% | 136.11x | 3.7 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6594 | 67.658 | 58.299 | +0.58% | -0.08% | 1.97x | 1.5 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 6.49 | 62.404 | 52.768 | +1.63% | -0.08% | 2.00x | 1.5 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.511e-06 | 61.935 | 48.206 | +1.15% | -0.25% | 8.00x | 2.8 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12299 | 55.926 | 55.769 | +0.80% | -0.05% | 1.04x | 3.1 | 2026-11-30T22:31:21.056673+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.356 | 821.24 | +1.94% | 0.96x |
| 2 | NEAR/USD | 72.331 | 3.0328 | +0.51% | 10.78x |
| 3 | RE/USD | 70.216 | 0.22198 | +0.68% | 3.64x |
| 4 | XDG/USD | 66.635 | 0.0584535 | -0.07% | 11.41x |
| 5 | DRV/USD | 62.952 | 0.39349 | +2.77% | 2.39x |
| 6 | HYPE/USD | 58.921 | 66.32 | +0.41% | 5.56x |
| 7 | SUI/USD | 58.299 | 0.6594 | -0.08% | 1.97x |
| 8 | SOL/USD | 56.264 | 71.52 | -0.11% | 2.92x |
| 9 | XLM/USD | 55.769 | 0.12299 | -0.05% | 1.04x |
| 10 | PUMP/USD | 53.372 | 0.002715 | -0.04% | 136.11x |
| 11 | AVAX/USD | 52.768 | 6.49 | -0.08% | 2.00x |
| 12 | PEPE/USD | 48.206 | 3.511e-06 | -0.25% | 8.00x |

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

- Persisted scans: 2502; predictions: 22320; observations: 1516168.
- Matured sampled outcomes across 1/6/24/48h: 58311; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46527620996 · **Generation:** 2502 · **Legacy run:** 46527620996
**Main quote time:** 2026-11-30T22:31:29.445236+00:00 · **Legacy report time:** 2026-11-30T22:32:26.557693+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 821.24 | 107.71 | +1.94% | 0.96x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | DRV/USD ⭐ | 0.39349 | 90.70 | +2.77% | 2.39x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 3 | NEAR/USD ⭐ | 3.0328 | 89.86 | +0.51% | 10.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RE/USD ⭐ | 0.22198 | 88.61 | +0.68% | 3.64x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | XDG/USD | 0.0584535 | 81.28 | -0.07% | 11.41x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 66.32 | 75.96 | +0.41% | 5.56x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD | 71.52 | 70.71 | -0.11% | 2.92x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | PUMP/USD | 0.002715 | 68.19 | -0.04% | 136.11x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6594 | 67.66 | -0.08% | 1.97x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 6.49 | 62.40 | -0.08% | 2.00x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.511e-06 | 61.93 | -0.25% | 8.00x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.12299 | 55.93 | -0.05% | 1.04x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.39349 | 86.57 | +2.77% | 2.39x | 5729 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 2 | RE/USD ⭐ | 0.22198 | 82.71 | +0.68% | 3.64x | 5485 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.042 | 82.22 | +0.51% | 10.78x | 12896 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD | 0.08123 | 81.84 | +0.86% | 3.58x | 2373 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** DRV/USD, NEAR/USD, RE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
