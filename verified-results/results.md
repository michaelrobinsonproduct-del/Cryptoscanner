# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T02:11:12.461498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47596316112
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9e2a290114f153825fe22a0715b87ac1c1c787fe (atomic ledger/results publication)
**Ledger generation:** 3188 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 58.88 | 96.533 | 82.143 | +4.12% | +1.20% | 1.84x | 3.4 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1356.72 | 72.004 | 69.276 | +2.17% | +0.97% | 0.79x | 1.8 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5677 | 71.613 | 61.598 | +1.19% | +0.58% | 1.71x | 3.5 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | BNB/USD | 434.23 | 70.949 | 66.379 | +2.23% | +0.62% | 1.15x | 2.8 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 253.37 | 68.969 | 69.737 | +2.36% | -0.32% | 1.08x | 3.6 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 43637.9 | 68.169 | 64.914 | +1.42% | +0.76% | 0.95x | 0.0 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 147.1791 | 67.152 | 67.701 | +2.12% | +0.83% | 0.53x | 4.2 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.255531 | 66.101 | 55.611 | +0.31% | +0.07% | 2.01x | 1.6 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DRV/USD | 0.3376 | 65.469 | 54.940 | +2.43% | +0.38% | 1.86x | 2.1 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.38211 | 63.410 | 61.737 | +1.53% | +0.74% | 0.80x | 7.9 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0451691 | 61.768 | 65.606 | +1.52% | +0.53% | 0.35x | 0.1 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74383 | 60.507 | 60.805 | +0.92% | +0.38% | 0.78x | 1.2 | 2026-12-06T02:11:04.153510+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 82.143 | 58.88 | +1.20% | 1.84x |
| 2 | XMR/USD | 69.737 | 253.37 | -0.32% | 1.08x |
| 3 | ETH/USD | 69.276 | 1356.72 | +0.97% | 0.79x |
| 4 | TAO/USD | 67.701 | 147.1791 | +0.83% | 0.53x |
| 5 | BNB/USD | 66.379 | 434.23 | +0.62% | 1.15x |
| 6 | XDG/USD | 65.606 | 0.0451691 | +0.53% | 0.35x |
| 7 | XBT/USD | 64.914 | 43637.9 | +0.76% | 0.95x |
| 8 | LINK/USD | 61.737 | 7.38211 | +0.74% | 0.80x |
| 9 | SUI/USD | 61.598 | 0.5677 | +0.58% | 1.71x |
| 10 | XRP/USD | 60.805 | 0.74383 | +0.38% | 0.78x |
| 11 | TRX/USD | 55.611 | 0.255531 | +0.07% | 2.01x |
| 12 | DRV/USD | 54.940 | 0.3376 | +0.38% | 1.86x |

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

- Persisted scans: 3188; predictions: 29217; observations: 1933462.
- Matured sampled outcomes across 1/6/24/48h: 81613; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 454 (sampled only; not a success-rate estimate).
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

**Writer:** 47596316112 · **Generation:** 3188 · **Legacy run:** 47596316112
**Main quote time:** 2026-12-06T02:11:12.461498+00:00 · **Legacy report time:** 2026-12-06T02:11:46.063842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 58.88 | 96.53 | +1.20% | 1.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1356.72 | 72.00 | +0.97% | 0.79x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD | 0.5677 | 71.61 | +0.58% | 1.71x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 4 | BNB/USD ⭐ | 434.23 | 70.95 | +0.62% | 1.15x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD | 253.37 | 68.97 | -0.32% | 1.08x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD | 43637.9 | 68.17 | +0.76% | 0.95x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 147.1791 | 67.15 | +0.83% | 0.53x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.255531 | 66.10 | +0.07% | 2.01x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | DRV/USD ⭐ | 0.3376 | 65.47 | +0.38% | 1.86x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD | 7.38211 | 63.41 | +0.74% | 0.80x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0451691 | 61.77 | +0.53% | 0.35x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.74383 | 60.51 | +0.38% | 0.78x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 58.93 | 100.00 | +1.20% | 1.84x | 79339 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BNB/USD ⭐ | 434.05 | 72.08 | +0.62% | 1.15x | 15795 | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | DRV/USD ⭐ | 0.3376 | 70.82 | +0.38% | 1.86x | 8359 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD, BNB/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
