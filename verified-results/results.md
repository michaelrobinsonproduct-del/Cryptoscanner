# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T10:00:53.723270+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51766321540
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3976aa113e6e842797ed9df3d37bc3f7db393cb2 (atomic ledger/results publication)
**Ledger generation:** 5366 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03882 | 92.550 | 91.122 | +6.91% | -0.56% | 1.43x | 2.6 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00961 | 91.645 | 70.316 | +7.25% | +1.27% | 4.00x | 20.9 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XBT/USD | 50378.3 | 87.585 | 71.397 | +2.43% | +0.24% | 3.01x | 1.2 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5976 | 85.489 | 70.489 | +2.45% | +0.00% | 3.18x | 3.3 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.82193 | 78.100 | 63.768 | +1.42% | -0.13% | 4.18x | 2.3 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2801 | 77.147 | 64.286 | +1.58% | -0.43% | 4.61x | 3.5 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 62.03 | 76.230 | 62.998 | +1.37% | -0.35% | 2.89x | 3.2 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.5531 | 75.609 | 75.936 | +11.35% | +0.68% | 0.63x | 5.4 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | ADA/USD | 0.133253 | 74.134 | 60.347 | +1.72% | -0.24% | 3.16x | 3.5 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1597.11 | 72.608 | 70.336 | +2.35% | -0.14% | 1.30x | 2.3 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | JTO/USD | 0.1801 | 65.794 | 68.497 | +8.82% | +0.51% | 0.48x | 15.5 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.68762 | 65.253 | 66.122 | +4.46% | -0.25% | 1.04x | 16.1 | 2026-12-25T10:00:46.176415+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.122 | 0.03882 | -0.56% | 1.43x |
| 2 | ANTS/USD | 75.936 | 0.5531 | +0.68% | 0.63x |
| 3 | XBT/USD | 71.397 | 50378.3 | +0.24% | 3.01x |
| 4 | SUI/USD | 70.489 | 0.5976 | +0.00% | 3.18x |
| 5 | ETH/USD | 70.336 | 1597.11 | -0.14% | 1.30x |
| 6 | MON/USD | 70.316 | 0.00961 | +1.27% | 4.00x |
| 7 | JTO/USD | 68.497 | 0.1801 | +0.51% | 0.48x |
| 8 | DGAI/USD | 66.122 | 0.68762 | -0.25% | 1.04x |
| 9 | NEAR/USD | 64.286 | 2.2801 | -0.43% | 4.61x |
| 10 | XRP/USD | 63.768 | 0.82193 | -0.13% | 4.18x |
| 11 | SOL/USD | 62.998 | 62.03 | -0.35% | 2.89x |
| 12 | ADA/USD | 60.347 | 0.133253 | -0.24% | 3.16x |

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

- Persisted scans: 5366; predictions: 52090; observations: 3240508.
- Matured sampled outcomes across 1/6/24/48h: 154973; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51766321540 · **Generation:** 5366 · **Legacy run:** 51766321540
**Main quote time:** 2026-12-25T10:00:53.723270+00:00 · **Legacy report time:** 2026-12-25T10:01:18.377715+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03882 | 92.55 | -0.56% | 1.43x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | MON/USD ⭐ | 0.00961 | 91.65 | +1.27% | 4.00x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 3 | XBT/USD ⭐ | 50378.3 | 87.58 | +0.24% | 3.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD | 0.5976 | 85.49 | +0.00% | 3.18x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.82193 | 78.10 | -0.13% | 4.18x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD | 2.2801 | 77.15 | -0.43% | 4.61x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 62.03 | 76.23 | -0.35% | 2.89x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | ANTS/USD | 0.5531 | 75.61 | +0.68% | 0.63x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 9 | ADA/USD | 0.133253 | 74.13 | -0.24% | 3.16x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1597.11 | 72.61 | -0.14% | 1.30x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | JTO/USD | 0.1801 | 65.79 | +0.51% | 0.48x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 12 | DGAI/USD | 0.68762 | 65.25 | -0.25% | 1.04x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 50375.9 | 89.54 | +0.24% | 3.01x | 179892 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00956 | 85.23 | +1.27% | 4.00x | 3516 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
