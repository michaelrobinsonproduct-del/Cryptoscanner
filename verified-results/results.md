# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:34:50.601796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49663642694
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c499826af3e0ac67a9c182d991b80b57be02b1b (atomic ledger/results publication)
**Ledger generation:** 4303 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10046 | 94.451 | 96.515 | +10.40% | +0.00% | 0.79x | 7.0 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 23.305 | 85.846 | 91.536 | +8.29% | +0.25% | 0.31x | 4.3 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.3372 | 83.153 | 66.829 | +1.81% | +0.26% | 2.87x | 1.7 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LIGHTER/USD | 2.186 | 79.927 | 67.199 | +9.85% | -0.45% | 33.92x | 22.9 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | ETH/USD | 1398.62 | 76.366 | 62.584 | +1.09% | +0.36% | 2.20x | 0.1 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.75101 | 75.625 | 59.688 | +0.76% | +0.19% | 4.09x | 1.2 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.49 | 73.781 | 70.640 | +2.58% | +0.06% | 1.28x | 4.8 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CRV/USD | 0.12296 | 73.223 | 71.478 | +5.46% | +0.24% | 1.05x | 6.5 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 9 | CC/USD | 0.07299 | 68.096 | 67.589 | +4.35% | -0.11% | 1.11x | 5.5 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DRV/USD | 0.30819 | 66.425 | 65.334 | +8.10% | -0.01% | 1.12x | 23.1 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.02179 | 62.580 | 67.146 | +1.92% | +0.43% | 0.33x | 2.5 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | QNT/USD | 115.25 | 61.771 | 65.509 | +3.65% | +0.42% | 0.42x | 7.0 | 2026-12-15T22:34:43.636609+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.515 | 0.10046 | +0.00% | 0.79x |
| 2 | VVV/USD | 91.536 | 23.305 | +0.25% | 0.31x |
| 3 | CRV/USD | 71.478 | 0.12296 | +0.24% | 1.05x |
| 4 | HYPE/USD | 70.640 | 62.49 | +0.06% | 1.28x |
| 5 | CC/USD | 67.589 | 0.07299 | -0.11% | 1.11x |
| 6 | LIGHTER/USD | 67.199 | 2.186 | -0.45% | 33.92x |
| 7 | LINK/USD | 67.146 | 7.02179 | +0.43% | 0.33x |
| 8 | NEAR/USD | 66.829 | 2.3372 | +0.26% | 2.87x |
| 9 | QNT/USD | 65.509 | 115.25 | +0.42% | 0.42x |
| 10 | DRV/USD | 65.334 | 0.30819 | -0.01% | 1.12x |
| 11 | ETH/USD | 62.584 | 1398.62 | +0.36% | 2.20x |
| 12 | XRP/USD | 59.688 | 0.75101 | +0.19% | 4.09x |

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

- Persisted scans: 4303; predictions: 41548; observations: 2602015.
- Matured sampled outcomes across 1/6/24/48h: 122753; gap abstentions: 38529. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49663642694 · **Generation:** 4303 · **Legacy run:** 49663642694
**Main quote time:** 2026-12-15T22:34:50.601796+00:00 · **Legacy report time:** 2026-12-15T22:35:24.043190+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10046 | 94.45 | +0.00% | 0.79x | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD | 23.305 | 85.85 | +0.25% | 0.31x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 2.3372 | 83.15 | +0.26% | 2.87x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | LIGHTER/USD | 2.186 | 79.93 | -0.45% | 33.92x | MODERATE 60/100 | VERY_HIGH 78/100 | Watch |
| 5 | ETH/USD | 1398.62 | 76.37 | +0.36% | 2.20x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.75101 | 75.62 | +0.19% | 4.09x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 62.49 | 73.78 | +0.06% | 1.28x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 8 | CRV/USD | 0.12296 | 73.22 | +0.24% | 1.05x | STRONG 72/100 | HIGH 67/100 | Watch |
| 9 | CC/USD | 0.07299 | 68.10 | -0.11% | 1.11x | WEAK 44/100 | HIGH 68/100 | Watch |
| 10 | DRV/USD | 0.30819 | 66.43 | -0.01% | 1.12x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 11 | LINK/USD | 7.02179 | 62.58 | +0.43% | 0.33x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | QNT/USD | 115.25 | 61.77 | +0.42% | 0.42x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10036 | 88.90 | +0.10% | 1.14x | 13312 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
