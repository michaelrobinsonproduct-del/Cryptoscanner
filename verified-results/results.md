# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T03:15:55.269082+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48923446355
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fe0c77e81e7536a5c23152aebde7fea7e15c8c6b (atomic ledger/results publication)
**Ledger generation:** 3860 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.77727 | 72.438 | 57.683 | +0.41% | -0.05% | 3.34x | 0.4 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47424.7 | 64.054 | 62.328 | +1.05% | +0.06% | 1.14x | 0.0 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1455 | 62.841 | 57.961 | +0.43% | +0.05% | 1.46x | 0.1 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5797 | 56.427 | 56.307 | +0.43% | -0.09% | 1.05x | 3.4 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0476068 | 55.320 | 52.902 | +0.69% | +0.02% | 1.23x | 0.7 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04701 | 54.776 | 39.350 | +0.81% | +0.09% | 19.99x | 4.3 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SOL/USD | 57.49 | 54.231 | 56.574 | +0.35% | +0.02% | 0.76x | 1.7 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.762 | 51.485 | 44.521 | +1.44% | +0.14% | 1.63x | 3.5 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 61/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.06977 | 49.670 | 48.867 | +3.95% | +1.03% | 0.57x | 20.1 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 722.52 | 48.899 | 58.374 | +0.78% | -0.58% | 0.34x | 4.1 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.26887 | 43.047 | 45.904 | +0.45% | +0.00% | 0.71x | 0.9 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.612e-06 | 41.275 | 39.417 | +0.36% | -0.03% | 1.20x | 2.8 | 2026-12-12T03:15:47.040629+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.328 | 47424.7 | +0.06% | 1.14x |
| 2 | ZEC/USD | 58.374 | 722.52 | -0.58% | 0.34x |
| 3 | ETH/USD | 57.961 | 1455 | +0.05% | 1.46x |
| 4 | XRP/USD | 57.683 | 0.77727 | -0.05% | 3.34x |
| 5 | SOL/USD | 56.574 | 57.49 | +0.02% | 0.76x |
| 6 | SUI/USD | 56.307 | 0.5797 | -0.09% | 1.05x |
| 7 | XDG/USD | 52.902 | 0.0476068 | +0.02% | 1.23x |
| 8 | SYRUP/USD | 48.867 | 0.06977 | +1.03% | 0.57x |
| 9 | TRX/USD | 45.904 | 0.26887 | +0.00% | 0.71x |
| 10 | AVAX/USD | 44.521 | 5.762 | +0.14% | 1.63x |
| 11 | PEPE/USD | 39.417 | 3.612e-06 | -0.03% | 1.20x |
| 12 | HBAR/USD | 39.350 | 0.04701 | +0.09% | 19.99x |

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

- Persisted scans: 3860; predictions: 36557; observations: 2336145.
- Matured sampled outcomes across 1/6/24/48h: 105342; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 767 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48923446355 · **Generation:** 3860 · **Legacy run:** 48923446355
**Main quote time:** 2026-12-12T03:15:55.269082+00:00 · **Legacy report time:** 2026-12-12T03:16:44.996405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.77727 | 72.44 | -0.05% | 3.34x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 47424.7 | 64.05 | +0.06% | 1.14x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1455 | 62.84 | +0.05% | 1.46x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5797 | 56.43 | -0.09% | 1.05x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0476068 | 55.32 | +0.02% | 1.23x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 6 | HBAR/USD | 0.04701 | 54.78 | +0.09% | 19.99x | STRONG 72/100 | HIGH 60/100 | Watch |
| 7 | SOL/USD | 57.49 | 54.23 | +0.02% | 0.76x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.762 | 51.48 | +0.14% | 1.63x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | SYRUP/USD | 0.06977 | 49.67 | +1.03% | 0.57x | MODERATE 45/100 | EXTREME 94/100 | Do nothing |
| 10 | ZEC/USD | 722.52 | 48.90 | -0.58% | 0.34x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.26887 | 43.05 | +0.00% | 0.71x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | PEPE/USD | 3.612e-06 | 41.27 | -0.03% | 1.20x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47408.4 | 64.87 | +0.06% | 1.14x | 160700 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1454.36 | 58.47 | +0.05% | 1.46x | 38050 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | AVAX/USD ⭐ | 5.762 | 48.74 | +0.14% | 1.63x | 2428 | MODERATE 69/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
