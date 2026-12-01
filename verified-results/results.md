# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T14:07:57.617532+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46663257347
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9126b0181ddf3285814026a5b02235bb4fa11b18 (atomic ledger/results publication)
**Ledger generation:** 2596 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.73 | 109.388 | 82.010 | +4.06% | +2.48% | 2.57x | 2.8 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1093 | 78.046 | 82.434 | +5.30% | +0.28% | 0.42x | 9.2 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1698.72 | 76.359 | 69.800 | +2.12% | -0.23% | 1.77x | 0.1 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.95033 | 75.599 | 60.483 | +0.90% | +0.02% | 2.60x | 1.6 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6755 | 75.555 | 60.850 | +0.94% | -0.06% | 3.55x | 1.5 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.07686 | 74.678 | 67.409 | +9.74% | +1.62% | 0.92x | 19.6 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | VVV/USD | 25.449 | 72.889 | 75.810 | +4.41% | -0.34% | 0.88x | 20.1 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 3.2226 | 68.722 | 70.258 | +2.71% | +0.10% | 0.80x | 7.5 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.835 | 67.648 | 74.468 | +11.98% | -0.68% | 0.66x | 21.6 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.150044 | 66.973 | 63.449 | +1.95% | -0.22% | 1.46x | 3.1 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SKY/USD | 0.05356 | 64.040 | 76.177 | +7.49% | -1.36% | 0.47x | 13.1 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | XBT/USD | 60544 | 62.286 | 66.820 | +1.69% | -0.18% | 0.64x | 0.0 | 2026-12-01T14:07:51.463778+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 82.434 | 0.1093 | +0.28% | 0.42x |
| 2 | HYPE/USD | 82.010 | 70.73 | +2.48% | 2.57x |
| 3 | SKY/USD | 76.177 | 0.05356 | -1.36% | 0.47x |
| 4 | VVV/USD | 75.810 | 25.449 | -0.34% | 0.88x |
| 5 | TRUMP/USD | 74.468 | 0.835 | -0.68% | 0.66x |
| 6 | NEAR/USD | 70.258 | 3.2226 | +0.10% | 0.80x |
| 7 | ETH/USD | 69.800 | 1698.72 | -0.23% | 1.77x |
| 8 | SYRUP/USD | 67.409 | 0.07686 | +1.62% | 0.92x |
| 9 | XBT/USD | 66.820 | 60544 | -0.18% | 0.64x |
| 10 | ADA/USD | 63.449 | 0.150044 | -0.22% | 1.46x |
| 11 | SUI/USD | 60.850 | 0.6755 | -0.06% | 3.55x |
| 12 | XRP/USD | 60.483 | 0.95033 | +0.02% | 2.60x |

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

- Persisted scans: 2596; predictions: 23348; observations: 1573504.
- Matured sampled outcomes across 1/6/24/48h: 61908; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46663257347 · **Generation:** 2596 · **Legacy run:** 46663257347
**Main quote time:** 2026-12-01T14:07:57.617532+00:00 · **Legacy report time:** 2026-12-01T14:09:06.854276+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.73 | 109.39 | +2.48% | 2.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1093 | 78.05 | +0.28% | 0.42x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1698.72 | 76.36 | -0.23% | 1.77x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.95033 | 75.60 | +0.02% | 2.60x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD | 0.6755 | 75.55 | -0.06% | 3.55x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | SYRUP/USD | 0.07686 | 74.68 | +1.62% | 0.92x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 7 | VVV/USD | 25.449 | 72.89 | -0.34% | 0.88x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | NEAR/USD | 3.2226 | 68.72 | +0.10% | 0.80x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 9 | TRUMP/USD | 0.835 | 67.65 | -0.68% | 0.66x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 10 | ADA/USD | 0.150044 | 66.97 | -0.22% | 1.46x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | SKY/USD | 0.05356 | 64.04 | -1.36% | 0.47x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 12 | XBT/USD | 60544 | 62.29 | -0.18% | 0.64x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.03 | 93.53 | +2.48% | 2.57x | 23480 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
