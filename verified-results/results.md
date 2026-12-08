# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:43:38.402678+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48144653807
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 46bdf35d47f214c90b17f2375c8d976899068137 (atomic ledger/results publication)
**Ledger generation:** 3445 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 339.03 | 95.138 | 95.128 | +7.34% | +0.09% | 0.96x | 9.7 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.3029 | 80.963 | 68.265 | +9.95% | -0.46% | 2.69x | 19.8 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | BILL/USD | 0.004124 | 78.983 | 68.362 | +9.30% | +0.17% | 1.98x | 17.0 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ZEC/USD | 761.93 | 74.740 | 72.506 | +3.02% | +0.79% | 0.83x | 7.2 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | AAVE/USD | 90.93 | 74.520 | 81.317 | +7.13% | +0.41% | 0.12x | 7.7 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.765e-06 | 74.515 | 78.678 | +4.87% | +0.37% | 0.40x | 5.3 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.278 | 73.541 | 67.201 | +5.94% | -1.42% | 2.35x | 18.5 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.9835 | 71.653 | 65.684 | +1.91% | +0.15% | 1.52x | 5.4 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HYPE/USD | 59.59 | 70.443 | 76.090 | +3.13% | +0.08% | 0.39x | 1.7 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 60.31 | 63.834 | 68.502 | +2.05% | -0.05% | 0.56x | 1.7 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0490798 | 62.793 | 61.050 | +1.11% | +0.35% | 1.00x | 3.3 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 47629.5 | 61.573 | 58.379 | +0.48% | +0.56% | 1.04x | 0.0 | 2026-12-08T19:43:31.780644+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.128 | 339.03 | +0.09% | 0.96x |
| 2 | AAVE/USD | 81.317 | 90.93 | +0.41% | 0.12x |
| 3 | PEPE/USD | 78.678 | 3.765e-06 | +0.37% | 0.40x |
| 4 | HYPE/USD | 76.090 | 59.59 | +0.08% | 0.39x |
| 5 | ZEC/USD | 72.506 | 761.93 | +0.79% | 0.83x |
| 6 | SOL/USD | 68.502 | 60.31 | -0.05% | 0.56x |
| 7 | BILL/USD | 68.362 | 0.004124 | +0.17% | 1.98x |
| 8 | ANTS/USD | 68.265 | 0.3029 | -0.46% | 2.69x |
| 9 | PIEVERSE/USD | 67.201 | 4.278 | -1.42% | 2.35x |
| 10 | NEAR/USD | 65.684 | 2.9835 | +0.15% | 1.52x |
| 11 | XDG/USD | 61.050 | 0.0490798 | +0.35% | 1.00x |
| 12 | XBT/USD | 58.379 | 47629.5 | +0.56% | 1.04x |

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

- Persisted scans: 3445; predictions: 32260; observations: 2089046.
- Matured sampled outcomes across 1/6/24/48h: 91807; gap abstentions: 34794. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48144653807 · **Generation:** 3445 · **Legacy run:** 48144653807
**Main quote time:** 2026-12-08T19:43:38.402678+00:00 · **Legacy report time:** 2026-12-08T19:44:10.562270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 339.03 | 95.14 | +0.09% | 0.96x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | ANTS/USD | 0.3029 | 80.96 | -0.46% | 2.69x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 3 | BILL/USD ⭐ | 0.004124 | 78.98 | +0.17% | 1.98x | STRONG 79/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD | 761.93 | 74.74 | +0.79% | 0.83x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 5 | AAVE/USD | 90.93 | 74.52 | +0.41% | 0.12x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.765e-06 | 74.51 | +0.37% | 0.40x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | PIEVERSE/USD | 4.278 | 73.54 | -1.42% | 2.35x | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NEAR/USD ⭐ | 2.9835 | 71.65 | +0.15% | 1.52x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | HYPE/USD | 59.59 | 70.44 | +0.08% | 0.39x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 60.31 | 63.83 | -0.05% | 0.56x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0490798 | 62.79 | +0.35% | 1.00x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 47629.5 | 61.57 | +0.56% | 1.04x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004124 | 75.54 | +0.17% | 1.98x | 2658 | STRONG 78/100 | HIGH 66/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9823 | 70.25 | +0.15% | 1.52x | 19133 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BILL/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
