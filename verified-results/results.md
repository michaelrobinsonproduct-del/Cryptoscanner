# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T02:25:54.641631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49197634540
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9fc89027d2d2e21c36c7b3b2f8188101f90cc22 (atomic ledger/results publication)
**Ledger generation:** 4062 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1474.66 | 76.749 | 56.342 | +0.38% | +1.08% | 2.90x | 2.6 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5314 | 73.824 | 58.513 | +1.01% | +1.41% | 1.83x | 7.1 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.685e-06 | 67.347 | 45.759 | +1.82% | +1.32% | 45.10x | 8.1 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78848 | 65.965 | 57.587 | +0.44% | +1.13% | 1.27x | 1.0 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.125426 | 64.816 | 45.735 | +1.40% | +0.82% | 4.05x | 4.3 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0099 | 63.376 | 51.031 | +1.37% | +1.74% | 1.36x | 4.5 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 148.99 | 62.330 | 41.186 | +0.48% | +1.23% | 3.51x | 4.5 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 57.61 | 62.080 | 56.326 | +0.31% | +1.18% | 0.99x | 1.7 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 40.23 | 56.852 | 55.414 | +0.52% | +1.00% | 0.64x | 2.5 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.09405 | 51.489 | 45.254 | +1.18% | +1.30% | 0.97x | 8.5 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003235 | 50.670 | 34.404 | +0.62% | +1.53% | 1.86x | 3.1 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0482342 | 45.210 | 44.431 | +0.77% | +1.32% | 0.42x | 0.4 | 2026-12-14T02:25:47.942474+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 58.513 | 2.5314 | +1.41% | 1.83x |
| 2 | XRP/USD | 57.587 | 0.78848 | +1.13% | 1.27x |
| 3 | ETH/USD | 56.342 | 1474.66 | +1.08% | 2.90x |
| 4 | SOL/USD | 56.326 | 57.61 | +1.18% | 0.99x |
| 5 | LTC/USD | 55.414 | 40.23 | +1.00% | 0.64x |
| 6 | UNI/USD | 51.031 | 4.0099 | +1.74% | 1.36x |
| 7 | PEPE/USD | 45.759 | 3.685e-06 | +1.32% | 45.10x |
| 8 | ADA/USD | 45.735 | 0.125426 | +0.82% | 4.05x |
| 9 | ALGO/USD | 45.254 | 0.09405 | +1.30% | 0.97x |
| 10 | XDG/USD | 44.431 | 0.0482342 | +1.32% | 0.42x |
| 11 | TAO/USD | 41.186 | 148.99 | +1.23% | 3.51x |
| 12 | PENGU/USD | 34.404 | 0.003235 | +1.53% | 1.86x |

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

- Persisted scans: 4062; predictions: 38942; observations: 2457680.
- Matured sampled outcomes across 1/6/24/48h: 115125; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49197634540 · **Generation:** 4062 · **Legacy run:** 49197634540
**Main quote time:** 2026-12-14T02:25:54.641631+00:00 · **Legacy report time:** 2026-12-14T02:26:41.113828+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1474.66 | 76.75 | +1.08% | 2.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5314 | 73.82 | +1.41% | 1.83x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.685e-06 | 67.35 | +1.32% | 45.10x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78848 | 65.97 | +1.13% | 1.27x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD ⭐ | 0.125426 | 64.82 | +0.82% | 4.05x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 4.0099 | 63.38 | +1.74% | 1.36x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 148.99 | 62.33 | +1.23% | 3.51x | STRONG 86/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 57.61 | 62.08 | +1.18% | 0.99x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 40.23 | 56.85 | +1.00% | 0.64x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | ALGO/USD | 0.09405 | 51.49 | +1.30% | 0.97x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | PENGU/USD | 0.003235 | 50.67 | +1.53% | 1.86x | STRONG 70/100 | HIGH 67/100 | Watch |
| 12 | XDG/USD | 0.0482342 | 45.21 | +1.32% | 0.42x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1475.03 | 67.52 | +1.08% | 2.90x | 30356 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.689e-06 | 64.86 | +1.32% | 45.10x | 2556 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.5314 | 62.97 | +1.41% | 1.83x | 8824 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD | 0.0069 | 60.51 | +1.02% | 4.02x | 3012 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78891 | 59.91 | +1.13% | 1.27x | 15434 | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD ⭐ | 4.0099 | 58.28 | +1.74% | 1.36x | 7473 | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.125426 | 57.49 | +0.82% | 4.05x | 3333 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD | 47650.9 | 56.95 | +0.96% | 1.02x | 110678 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, NEAR/USD, PEPE/USD, XRP/USD, ADA/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
