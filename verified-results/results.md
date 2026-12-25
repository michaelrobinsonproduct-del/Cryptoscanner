# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T16:41:20.574253+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51815364293
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5e786089a245e14f7d34c3ff455956c41942b4c (atomic ledger/results publication)
**Ledger generation:** 5394 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.71111 | 85.139 | 83.212 | +8.03% | +0.46% | 0.96x | 11.1 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.08578 | 83.825 | 66.195 | +3.98% | +0.97% | 2.28x | 1.2 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03785 | 80.137 | 66.694 | +4.24% | +0.42% | 2.13x | 2.6 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 390.08 | 64.857 | 63.992 | +1.54% | +0.35% | 0.91x | 3.6 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CRV/USD | 0.13689 | 54.916 | 40.791 | +1.78% | -0.17% | 5.00x | 9.5 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ETH/USD | 1573.32 | 54.039 | 60.060 | +0.83% | -0.03% | 0.41x | 1.5 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 49335.2 | 51.727 | 57.156 | +0.31% | -0.04% | 0.48x | 0.0 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEPE/USD | 3.92e-06 | 44.546 | 39.888 | +0.26% | -0.28% | 1.61x | 7.7 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ANTS/USD | 0.5069 | 39.920 | 45.688 | +2.05% | +0.38% | 0.23x | 7.9 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | TAO/USD | 169.1918 | 39.599 | 43.766 | +0.34% | -0.08% | 0.62x | 4.7 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 465.28 | 33.817 | 37.240 | +0.41% | -0.01% | 0.66x | 2.2 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.561 | 30.273 | 38.182 | +0.36% | +0.00% | 0.21x | 1.8 | 2026-12-25T16:41:14.344174+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 83.212 | 0.71111 | +0.46% | 0.96x |
| 2 | NIGHT/USD | 66.694 | 0.03785 | +0.42% | 2.13x |
| 3 | CC/USD | 66.195 | 0.08578 | +0.97% | 2.28x |
| 4 | XMR/USD | 63.992 | 390.08 | +0.35% | 0.91x |
| 5 | ETH/USD | 60.060 | 1573.32 | -0.03% | 0.41x |
| 6 | XBT/USD | 57.156 | 49335.2 | -0.04% | 0.48x |
| 7 | ANTS/USD | 45.688 | 0.5069 | +0.38% | 0.23x |
| 8 | TAO/USD | 43.766 | 169.1918 | -0.08% | 0.62x |
| 9 | CRV/USD | 40.791 | 0.13689 | -0.17% | 5.00x |
| 10 | PEPE/USD | 39.888 | 3.92e-06 | -0.28% | 1.61x |
| 11 | DOT/USD | 38.182 | 0.561 | +0.00% | 0.21x |
| 12 | BNB/USD | 37.240 | 465.28 | -0.01% | 0.66x |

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

- Persisted scans: 5394; predictions: 52415; observations: 3257392.
- Matured sampled outcomes across 1/6/24/48h: 156180; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51815364293 · **Generation:** 5394 · **Legacy run:** 51815364293
**Main quote time:** 2026-12-25T16:41:20.574253+00:00 · **Legacy report time:** 2026-12-25T16:41:50.686207+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.71111 | 85.14 | +0.46% | 0.96x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 2 | CC/USD ⭐ | 0.08578 | 83.82 | +0.97% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03785 | 80.14 | +0.42% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 390.08 | 64.86 | +0.35% | 0.91x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | CRV/USD | 0.13689 | 54.92 | -0.17% | 5.00x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 6 | ETH/USD | 1573.32 | 54.04 | -0.03% | 0.41x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XBT/USD | 49335.2 | 51.73 | -0.04% | 0.48x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEPE/USD | 3.92e-06 | 44.55 | -0.28% | 1.61x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | ANTS/USD | 0.5069 | 39.92 | +0.38% | 0.23x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 10 | TAO/USD | 169.1918 | 39.60 | -0.08% | 0.62x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 465.28 | 33.82 | -0.01% | 0.66x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | DOT/USD | 0.561 | 30.27 | +0.00% | 0.21x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08578 | 95.75 | +0.97% | 2.28x | 8130 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03786 | 90.52 | +0.42% | 2.13x | 14825 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
