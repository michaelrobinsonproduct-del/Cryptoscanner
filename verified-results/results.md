# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T22:11:31.220094+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49170051153
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a829affe38a29b8bfd96ebfe926c1f86c9462de0 (atomic ledger/results publication)
**Ledger generation:** 4045 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02409 | 86.505 | 70.465 | +8.12% | +0.21% | 3.11x | 20.8 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78615 | 76.486 | 62.443 | +1.15% | -0.19% | 2.53x | 1.3 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.41 | 71.771 | 79.216 | +3.58% | -0.34% | 0.43x | 1.6 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XPL/USD | 0.0276 | 68.708 | 72.307 | +8.07% | +0.14% | 0.57x | 10.8 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XBT/USD | 47722.8 | 66.042 | 56.756 | +0.25% | -0.13% | 1.99x | 0.0 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 722.34 | 62.723 | 61.321 | +1.17% | -0.02% | 1.15x | 3.7 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1469.75 | 60.715 | 60.844 | +0.84% | -0.17% | 1.07x | 0.1 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.4947 | 57.591 | 59.083 | +0.87% | -0.17% | 0.94x | 4.0 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SOL/USD | 57.44 | 52.760 | 58.421 | +0.61% | -0.29% | 0.58x | 1.7 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5548 | 47.672 | 51.805 | +3.10% | -0.22% | 0.69x | 3.6 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DCR/USD | 9.546 | 44.839 | 34.219 | +0.78% | -0.04% | 2.08x | 4.2 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | TRX/USD | 0.276227 | 36.932 | 42.456 | +1.28% | +0.07% | 0.41x | 2.9 | 2026-12-13T22:11:24.528052+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.216 | 61.41 | -0.34% | 0.43x |
| 2 | XPL/USD | 72.307 | 0.0276 | +0.14% | 0.57x |
| 3 | KAS/USD | 70.465 | 0.02409 | +0.21% | 3.11x |
| 4 | XRP/USD | 62.443 | 0.78615 | -0.19% | 2.53x |
| 5 | ZEC/USD | 61.321 | 722.34 | -0.02% | 1.15x |
| 6 | ETH/USD | 60.844 | 1469.75 | -0.17% | 1.07x |
| 7 | NEAR/USD | 59.083 | 2.4947 | -0.17% | 0.94x |
| 8 | SOL/USD | 58.421 | 57.44 | -0.29% | 0.58x |
| 9 | XBT/USD | 56.756 | 47722.8 | -0.13% | 1.99x |
| 10 | DOT/USD | 51.805 | 0.5548 | -0.22% | 0.69x |
| 11 | TRX/USD | 42.456 | 0.276227 | +0.07% | 0.41x |
| 12 | DCR/USD | 34.219 | 9.546 | -0.04% | 2.08x |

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

- Persisted scans: 4045; predictions: 38768; observations: 2447446.
- Matured sampled outcomes across 1/6/24/48h: 114283; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49170051153 · **Generation:** 4045 · **Legacy run:** 49170051153
**Main quote time:** 2026-12-13T22:11:31.220094+00:00 · **Legacy report time:** 2026-12-13T22:12:24.450087+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02409 | 86.51 | +0.21% | 3.11x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | XRP/USD | 0.78615 | 76.49 | -0.19% | 2.53x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 61.41 | 71.77 | -0.34% | 0.43x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | XPL/USD | 0.0276 | 68.71 | +0.14% | 0.57x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 5 | XBT/USD | 47722.8 | 66.04 | -0.13% | 1.99x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 722.34 | 62.72 | -0.02% | 1.15x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1469.75 | 60.71 | -0.17% | 1.07x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.4947 | 57.59 | -0.17% | 0.94x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | SOL/USD | 57.44 | 52.76 | -0.29% | 0.58x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DOT/USD | 0.5548 | 47.67 | -0.22% | 0.69x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DCR/USD | 9.546 | 44.84 | -0.04% | 2.08x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 12 | TRX/USD | 0.276227 | 36.93 | +0.07% | 0.41x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02409 | 82.16 | +0.21% | 3.11x | 3653 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | STRK/USD | 0.03875 | 79.41 | +1.07% | 2.87x | 2898 | STRONG 90/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
