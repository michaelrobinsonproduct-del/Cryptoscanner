# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T01:37:26.879963+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48913140800
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4df59523340b5ccb473dc1c43fa4579af8c824b0 (atomic ledger/results publication)
**Ledger generation:** 3852 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47388.4 | 79.821 | 61.786 | +0.97% | +0.61% | 3.03x | 0.0 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1248 | 72.883 | 50.153 | +4.44% | +1.55% | 4.05x | 24.1 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ZEC/USD | 719.88 | 72.482 | 56.341 | +0.41% | +0.23% | 2.86x | 3.1 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.047529 | 69.784 | 51.807 | +0.53% | +0.60% | 3.11x | 0.7 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.77638 | 63.918 | 57.006 | +0.30% | +0.42% | 1.48x | 0.1 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1456.08 | 61.994 | 58.483 | +0.50% | +0.49% | 1.10x | 0.1 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 57.56 | 57.242 | 57.430 | +0.47% | +0.42% | 0.77x | 1.7 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 340.14 | 56.610 | 50.370 | +0.60% | +0.02% | 1.61x | 17.7 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.74 | 53.652 | 41.759 | +1.06% | +0.56% | 1.91x | 3.5 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 10 | FET/USD | 0.087 | 53.398 | 34.342 | +0.69% | +0.81% | 8.70x | 11.5 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 11 | VVV/USD | 22.151 | 52.348 | 57.270 | +1.30% | +0.69% | 0.16x | 9.9 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02534 | 41.834 | 32.010 | +0.36% | +0.20% | 1.88x | 7.9 | 2026-12-12T01:37:18.152197+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.786 | 47388.4 | +0.61% | 3.03x |
| 2 | ETH/USD | 58.483 | 1456.08 | +0.49% | 1.10x |
| 3 | SOL/USD | 57.430 | 57.56 | +0.42% | 0.77x |
| 4 | VVV/USD | 57.270 | 22.151 | +0.69% | 0.16x |
| 5 | XRP/USD | 57.006 | 0.77638 | +0.42% | 1.48x |
| 6 | ZEC/USD | 56.341 | 719.88 | +0.23% | 2.86x |
| 7 | XDG/USD | 51.807 | 0.047529 | +0.60% | 3.11x |
| 8 | XMR/USD | 50.370 | 340.14 | +0.02% | 1.61x |
| 9 | PONS/USD | 50.153 | 0.1248 | +1.55% | 4.05x |
| 10 | AVAX/USD | 41.759 | 5.74 | +0.56% | 1.91x |
| 11 | FET/USD | 34.342 | 0.087 | +0.81% | 8.70x |
| 12 | XPL/USD | 32.010 | 0.02534 | +0.20% | 1.88x |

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

- Persisted scans: 3852; predictions: 36464; observations: 2331337.
- Matured sampled outcomes across 1/6/24/48h: 105066; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 764 (sampled only; not a success-rate estimate).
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

**Writer:** 48913140800 · **Generation:** 3852 · **Legacy run:** 48913140800
**Main quote time:** 2026-12-12T01:37:26.879963+00:00 · **Legacy report time:** 2026-12-12T01:38:15.436243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47388.4 | 79.82 | +0.61% | 3.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1248 | 72.88 | +1.55% | 4.05x | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD ⭐ | 719.88 | 72.48 | +0.23% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.047529 | 69.78 | +0.60% | 3.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77638 | 63.92 | +0.42% | 1.48x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1456.08 | 61.99 | +0.49% | 1.10x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 57.56 | 57.24 | +0.42% | 0.77x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD | 340.14 | 56.61 | +0.02% | 1.61x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | AVAX/USD ⭐ | 5.74 | 53.65 | +0.56% | 1.91x | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 10 | FET/USD | 0.087 | 53.40 | +0.81% | 8.70x | STRONG 77/100 | HIGH 66/100 | Watch |
| 11 | VVV/USD | 22.151 | 52.35 | +0.69% | 0.16x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | XPL/USD | 0.02534 | 41.83 | +0.20% | 1.88x | MODERATE 56/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1257 | 83.33 | +1.55% | 4.05x | 3711 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | XBT/USD ⭐ | 47394.8 | 73.59 | +0.61% | 3.03x | 162687 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0475711 | 65.23 | +0.60% | 3.11x | 5627 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 719.64 | 63.54 | +0.23% | 2.86x | 27295 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1455.94 | 59.67 | +0.49% | 1.10x | 38768 | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.77668 | 58.94 | +0.42% | 1.48x | 26159 | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | SYRUP/USD | 0.06881 | 56.45 | +1.56% | 1.69x | 2162 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.741 | 53.71 | +0.56% | 1.91x | 2439 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XBT/USD, PONS/USD, ZEC/USD, XDG/USD, XRP/USD, ETH/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
