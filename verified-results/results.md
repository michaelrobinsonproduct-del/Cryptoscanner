# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T20:22:32.091969+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46736423633
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** fd7b420da2b6aa61a24a39a33acc55506ece7e19 (atomic ledger/results publication)
**Ledger generation:** 2633 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002954 | 103.762 | 89.945 | +5.39% | -0.24% | 3.85x | 3.4 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2807 | 91.799 | 85.882 | +4.56% | +0.18% | 1.50x | 2.1 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.95713 | 82.169 | 66.274 | +1.62% | +0.18% | 3.25x | 0.1 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 865.77 | 80.568 | 71.752 | +2.70% | +0.03% | 1.87x | 4.3 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.01445 | 76.508 | 78.737 | +10.47% | +0.69% | 0.43x | 6.9 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PYTH/USD | 0.0496 | 74.543 | 71.117 | +6.80% | -0.32% | 1.50x | 10.1 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ENA/USD | 0.108 | 69.671 | 75.548 | +4.05% | +0.00% | 0.41x | 9.3 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.095106 | 67.746 | 72.110 | +5.81% | +0.51% | 0.31x | 2.8 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.07789 | 66.300 | 70.828 | +11.21% | -0.14% | 0.62x | 12.9 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 68.65 | 64.752 | 61.275 | +1.00% | -0.06% | 1.38x | 1.5 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XLM/USD | 0.125894 | 64.386 | 62.221 | +1.43% | -0.05% | 1.24x | 0.1 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 60498.9 | 62.689 | 66.289 | +1.61% | +0.04% | 0.62x | 0.0 | 2026-12-01T20:22:24.177318+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 89.945 | 0.002954 | -0.24% | 3.85x |
| 2 | NEAR/USD | 85.882 | 3.2807 | +0.18% | 1.50x |
| 3 | WLFI/USD | 78.737 | 0.01445 | +0.69% | 0.43x |
| 4 | ENA/USD | 75.548 | 0.108 | +0.00% | 0.41x |
| 5 | CAP/USD | 72.110 | 0.095106 | +0.51% | 0.31x |
| 6 | ZEC/USD | 71.752 | 865.77 | +0.03% | 1.87x |
| 7 | PYTH/USD | 71.117 | 0.0496 | -0.32% | 1.50x |
| 8 | SYRUP/USD | 70.828 | 0.07789 | -0.14% | 0.62x |
| 9 | XBT/USD | 66.289 | 60498.9 | +0.04% | 0.62x |
| 10 | XRP/USD | 66.274 | 0.95713 | +0.18% | 3.25x |
| 11 | XLM/USD | 62.221 | 0.125894 | -0.05% | 1.24x |
| 12 | HYPE/USD | 61.275 | 68.65 | -0.06% | 1.38x |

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

- Persisted scans: 2633; predictions: 23792; observations: 1596099.
- Matured sampled outcomes across 1/6/24/48h: 63667; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 236 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46736423633 · **Generation:** 2633 · **Legacy run:** 46736423633
**Main quote time:** 2026-12-01T20:22:32.091969+00:00 · **Legacy report time:** 2026-12-01T20:23:17.623949+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002954 | 103.76 | -0.24% | 3.85x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.2807 | 91.80 | +0.18% | 1.50x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.95713 | 82.17 | +0.18% | 3.25x | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 865.77 | 80.57 | +0.03% | 1.87x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | WLFI/USD | 0.01445 | 76.51 | +0.69% | 0.43x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 6 | PYTH/USD | 0.0496 | 74.54 | -0.32% | 1.50x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 7 | ENA/USD | 0.108 | 69.67 | +0.00% | 0.41x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.095106 | 67.75 | +0.51% | 0.31x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 9 | SYRUP/USD | 0.07789 | 66.30 | -0.14% | 0.62x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 10 | HYPE/USD | 68.65 | 64.75 | -0.06% | 1.38x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | XLM/USD | 0.125894 | 64.39 | -0.05% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 60498.9 | 62.69 | +0.04% | 0.62x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2797 | 97.06 | +0.18% | 1.50x | 21213 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.95757 | 79.26 | +0.18% | 3.25x | 23292 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
