# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T19:58:50.636169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46303499750
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** eb8397d069842fdfe33de90deebe6d41be9ac8c2 (atomic ledger/results publication)
**Ledger generation:** 2346 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.53e-06 | 90.312 | 74.034 | +4.56% | +0.26% | 3.32x | 5.7 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 65.72 | 86.828 | 87.721 | +4.78% | +0.08% | 0.87x | 1.5 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 755.34 | 84.302 | 89.085 | +5.02% | +0.02% | 0.51x | 2.1 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.05525 | 83.497 | 85.800 | +4.92% | -0.45% | 1.00x | 7.3 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | DRV/USD | 0.37381 | 77.109 | 77.602 | +8.08% | +0.40% | 0.75x | 0.3 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.05091 | 76.819 | 69.015 | +8.76% | +0.79% | 1.39x | 13.8 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SOL/USD | 72.23 | 75.478 | 71.689 | +2.48% | +0.04% | 1.36x | 1.4 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TAO/USD | 186.9315 | 70.860 | 71.587 | +2.82% | +0.21% | 0.82x | 4.3 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002706 | 65.093 | 74.884 | +6.58% | -0.26% | 0.15x | 11.1 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | XBT/USD | 60410.8 | 65.014 | 67.825 | +1.83% | +0.05% | 0.69x | 0.0 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.94791 | 64.853 | 61.190 | +0.92% | +0.17% | 1.28x | 0.5 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZRO/USD | 1.136 | 63.430 | 72.438 | +7.17% | +0.00% | 0.10x | 17.6 | 2026-11-29T19:58:43.761216+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 89.085 | 755.34 | +0.02% | 0.51x |
| 2 | HYPE/USD | 87.721 | 65.72 | +0.08% | 0.87x |
| 3 | NIGHT/USD | 85.800 | 0.05525 | -0.45% | 1.00x |
| 4 | DRV/USD | 77.602 | 0.37381 | +0.40% | 0.75x |
| 5 | PUMP/USD | 74.884 | 0.002706 | -0.26% | 0.15x |
| 6 | PEPE/USD | 74.034 | 3.53e-06 | +0.26% | 3.32x |
| 7 | ZRO/USD | 72.438 | 1.136 | +0.00% | 0.10x |
| 8 | SOL/USD | 71.689 | 72.23 | +0.04% | 1.36x |
| 9 | TAO/USD | 71.587 | 186.9315 | +0.21% | 0.82x |
| 10 | TRUST/USD | 69.015 | 0.05091 | +0.79% | 1.39x |
| 11 | XBT/USD | 67.825 | 60410.8 | +0.05% | 0.69x |
| 12 | XRP/USD | 61.190 | 0.94791 | +0.17% | 1.28x |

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

- Persisted scans: 2346; predictions: 20565; observations: 1421128.
- Matured sampled outcomes across 1/6/24/48h: 52190; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46303499750 · **Generation:** 2346 · **Legacy run:** 46303499750
**Main quote time:** 2026-11-29T19:58:50.636169+00:00 · **Legacy report time:** 2026-11-29T19:59:29.557933+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.53e-06 | 90.31 | +0.26% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 65.72 | 86.83 | +0.08% | 0.87x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 755.34 | 84.30 | +0.02% | 0.51x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.05525 | 83.50 | -0.45% | 1.00x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | DRV/USD | 0.37381 | 77.11 | +0.40% | 0.75x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |
| 6 | TRUST/USD | 0.05091 | 76.82 | +0.79% | 1.39x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 7 | SOL/USD | 72.23 | 75.48 | +0.04% | 1.36x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 186.9315 | 70.86 | +0.21% | 0.82x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD | 0.002706 | 65.09 | -0.26% | 0.15x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 10 | XBT/USD | 60410.8 | 65.01 | +0.05% | 0.69x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.94791 | 64.85 | +0.17% | 1.28x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 12 | ZRO/USD | 1.136 | 63.43 | +0.00% | 0.10x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.529e-06 | 91.38 | +0.26% | 3.32x | 6817 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
