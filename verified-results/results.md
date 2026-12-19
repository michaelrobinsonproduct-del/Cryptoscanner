# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T19:02:41.626396+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50526398270
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51e7113b3346c1849263cf7ddc62778113545605 (atomic ledger/results publication)
**Ledger generation:** 4708 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03836 | 95.010 | 89.456 | +6.91% | +0.95% | 1.08x | 2.6 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 2 | TAO/USD | 178.3808 | 90.462 | 97.324 | +8.62% | -0.06% | 0.34x | 5.4 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 46921.6 | 88.670 | 73.699 | +2.67% | +0.08% | 2.46x | 0.0 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.133e-06 | 88.275 | 83.345 | +4.39% | +0.83% | 1.08x | 4.8 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1278 | 84.001 | 88.333 | +6.23% | +0.55% | 0.29x | 7.8 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 59.81 | 80.977 | 79.888 | +3.67% | +0.15% | 1.03x | 1.7 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2616 | 78.790 | 83.272 | +11.51% | -0.15% | 0.63x | 7.7 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 43.34 | 75.493 | 78.830 | +3.73% | +0.39% | 0.47x | 4.6 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0496995 | 72.091 | 74.227 | +3.78% | +0.06% | 0.76x | 1.9 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1547.16 | 71.498 | 69.919 | +2.15% | +0.27% | 1.02x | 0.3 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XMR/USD | 370.87 | 68.777 | 76.992 | +3.60% | -0.54% | 0.45x | 6.5 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79005 | 68.108 | 72.548 | +2.60% | +0.26% | 0.42x | 1.3 | 2026-12-19T19:02:33.400933+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.324 | 178.3808 | -0.06% | 0.34x |
| 2 | NIGHT/USD | 89.456 | 0.03836 | +0.95% | 1.08x |
| 3 | ENA/USD | 88.333 | 0.1278 | +0.55% | 0.29x |
| 4 | PEPE/USD | 83.345 | 4.133e-06 | +0.83% | 1.08x |
| 5 | WLD/USD | 83.272 | 0.2616 | -0.15% | 0.63x |
| 6 | SOL/USD | 79.888 | 59.81 | +0.15% | 1.03x |
| 7 | LTC/USD | 78.830 | 43.34 | +0.39% | 0.47x |
| 8 | XMR/USD | 76.992 | 370.87 | -0.54% | 0.45x |
| 9 | XDG/USD | 74.227 | 0.0496995 | +0.06% | 0.76x |
| 10 | XBT/USD | 73.699 | 46921.6 | +0.08% | 2.46x |
| 11 | XRP/USD | 72.548 | 0.79005 | +0.26% | 0.42x |
| 12 | ETH/USD | 69.919 | 1547.16 | +0.27% | 1.02x |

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

- Persisted scans: 4708; predictions: 46360; observations: 2844927.
- Matured sampled outcomes across 1/6/24/48h: 136666; gap abstentions: 44786. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50526398270 · **Generation:** 4708 · **Legacy run:** 50526398270
**Main quote time:** 2026-12-19T19:02:41.626396+00:00 · **Legacy report time:** 2026-12-19T19:03:11.766305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03836 | 95.01 | +0.95% | 1.08x | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | TAO/USD | 178.3808 | 90.46 | -0.06% | 0.34x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD ⭐ | 46921.6 | 88.67 | +0.08% | 2.46x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 4.133e-06 | 88.28 | +0.83% | 1.08x | STRONG 89/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.1278 | 84.00 | +0.55% | 0.29x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD ⭐ | 59.81 | 80.98 | +0.15% | 1.03x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | WLD/USD | 0.2616 | 78.79 | -0.15% | 0.63x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 43.34 | 75.49 | +0.39% | 0.47x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0496995 | 72.09 | +0.06% | 0.76x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD ⭐ | 1547.16 | 71.50 | +0.27% | 1.02x | STRONG 81/100 | HIGH 62/100 | Watch |
| 11 | XMR/USD | 370.87 | 68.78 | -0.54% | 0.45x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.79005 | 68.11 | +0.26% | 0.42x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.08 | 95.32 | +0.32% | 30.47x | 3929 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.82 | 93.55 | +0.15% | 1.03x | 37053 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD ⭐ | 4.133e-06 | 93.12 | +0.83% | 1.08x | 11927 | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03839 | 92.42 | +0.95% | 1.08x | 19344 | STRONG 91/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD ⭐ | 46905 | 89.67 | +0.08% | 2.46x | 147352 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1546.13 | 77.75 | +0.27% | 1.02x | 48886 | STRONG 84/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, XBT/USD, PEPE/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
