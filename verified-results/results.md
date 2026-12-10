# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T09:38:52.765495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48515945987
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f214c3f26d31e68656e72dd3d620429bb437bae0 (atomic ledger/results publication)
**Ledger generation:** 3659 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 599; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.028 | 65.051 | 53.027 | +0.70% | -0.60% | 2.66x | 6.8 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5431 | 45.429 | 52.623 | +0.85% | -0.18% | 0.37x | 3.7 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | FET/USD | 0.0878 | 42.006 | 45.782 | +1.04% | -0.79% | 1.02x | 11.4 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | XDC/USD | 0.02459 | 41.154 | 42.124 | +2.76% | -0.73% | 1.27x | 20.3 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 5 | WIF/USD | 0.1185 | 36.072 | 35.489 | +2.42% | -0.25% | 1.18x | 25.3 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 18/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | POL/USD | 0.06282 | 25.834 | 32.495 | +0.54% | -0.25% | 0.46x | 9.5 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4465 | 20.382 | 28.190 | +0.55% | +0.08% | 0.18x | 16.6 | 2026-12-10T09:38:46.438024+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 53.027 | 25.028 | -0.60% | 2.66x |
| 2 | DOT/USD | 52.623 | 0.5431 | -0.18% | 0.37x |
| 3 | FET/USD | 45.782 | 0.0878 | -0.79% | 1.02x |
| 4 | XDC/USD | 42.124 | 0.02459 | -0.73% | 1.27x |
| 5 | WIF/USD | 35.489 | 0.1185 | -0.25% | 1.18x |
| 6 | POL/USD | 32.495 | 0.06282 | -0.25% | 0.46x |
| 7 | PEARL/USD | 28.190 | 1.4465 | +0.08% | 0.18x |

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

- Persisted scans: 3659; predictions: 34399; observations: 2216654.
- Matured sampled outcomes across 1/6/24/48h: 96908; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48515945987 · **Generation:** 3659 · **Legacy run:** 48515945987
**Main quote time:** 2026-12-10T09:38:52.765495+00:00 · **Legacy report time:** 2026-12-10T09:39:23.838520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.028 | 65.05 | -0.60% | 2.66x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | DOT/USD | 0.5431 | 45.43 | -0.18% | 0.37x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | FET/USD | 0.0878 | 42.01 | -0.79% | 1.02x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | XDC/USD | 0.02459 | 41.15 | -0.73% | 1.27x | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing |
| 5 | WIF/USD | 0.1185 | 36.07 | -0.25% | 1.18x | WEAK 18/100 | EXTREME 92/100 | Do nothing |
| 6 | POL/USD | 0.06282 | 25.83 | -0.25% | 0.46x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | PEARL/USD | 1.4465 | 20.38 | +0.08% | 0.18x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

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
