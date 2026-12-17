# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T09:05:07.563825+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50015636995
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d7bac9c4a5e0dac92362fea20cd5763a6feed65 (atomic ledger/results publication)
**Ledger generation:** 4477 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.38842 | 106.960 | 96.777 | +6.22% | -0.35% | 2.20x | 3.5 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5494 | 90.353 | 83.982 | +4.27% | -0.18% | 1.73x | 1.8 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1401.87 | 85.670 | 77.147 | +3.17% | -0.37% | 2.04x | 0.1 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 56.16 | 82.248 | 80.093 | +3.71% | -0.27% | 1.35x | 1.8 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5572 | 80.940 | 71.430 | +4.40% | -0.25% | 2.08x | 1.8 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XLM/USD | 0.11708 | 79.512 | 75.916 | +3.23% | -0.15% | 1.44x | 3.3 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75507 | 79.448 | 76.144 | +3.05% | -0.26% | 1.46x | 0.4 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AAVE/USD | 91.84 | 79.331 | 89.714 | +6.42% | -0.57% | 0.25x | 6.5 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.125274 | 77.972 | 80.708 | +4.00% | -0.06% | 0.75x | 4.6 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 157.8644 | 77.494 | 82.072 | +4.40% | -0.21% | 0.65x | 6.3 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.06772 | 72.576 | 75.957 | +7.75% | +0.52% | 0.40x | 20.7 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | XBT/USD | 44881.3 | 70.373 | 69.320 | +2.05% | -0.59% | 1.40x | 0.0 | 2026-12-17T09:05:01.610577+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 96.777 | 7.38842 | -0.35% | 2.20x |
| 2 | AAVE/USD | 89.714 | 91.84 | -0.57% | 0.25x |
| 3 | SUI/USD | 83.982 | 0.5494 | -0.18% | 1.73x |
| 4 | TAO/USD | 82.072 | 157.8644 | -0.21% | 0.65x |
| 5 | ADA/USD | 80.708 | 0.125274 | -0.06% | 0.75x |
| 6 | SOL/USD | 80.093 | 56.16 | -0.27% | 1.35x |
| 7 | ETH/USD | 77.147 | 1401.87 | -0.37% | 2.04x |
| 8 | XRP/USD | 76.144 | 0.75507 | -0.26% | 1.46x |
| 9 | FARTCOIN/USD | 75.957 | 0.06772 | +0.52% | 0.40x |
| 10 | XLM/USD | 75.916 | 0.11708 | -0.15% | 1.44x |
| 11 | DOT/USD | 71.430 | 0.5572 | -0.25% | 2.08x |
| 12 | XBT/USD | 69.320 | 44881.3 | -0.59% | 1.40x |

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

- Persisted scans: 4477; predictions: 43596; observations: 2706332.
- Matured sampled outcomes across 1/6/24/48h: 128547; gap abstentions: 40995. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50015636995 · **Generation:** 4477 · **Legacy run:** 50015636995
**Main quote time:** 2026-12-17T09:05:07.563825+00:00 · **Legacy report time:** 2026-12-17T09:05:31.443975+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.38842 | 106.96 | -0.35% | 2.20x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5494 | 90.35 | -0.18% | 1.73x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1401.87 | 85.67 | -0.37% | 2.04x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 56.16 | 82.25 | -0.27% | 1.35x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD | 0.5572 | 80.94 | -0.25% | 2.08x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XLM/USD | 0.11708 | 79.51 | -0.15% | 1.44x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.75507 | 79.45 | -0.26% | 1.46x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | AAVE/USD | 91.84 | 79.33 | -0.57% | 0.25x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.125274 | 77.97 | -0.06% | 0.75x | WEAK 44/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 157.8644 | 77.49 | -0.21% | 0.65x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 11 | FARTCOIN/USD | 0.06772 | 72.58 | +0.52% | 0.40x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 12 | XBT/USD | 44881.3 | 70.37 | -0.59% | 1.40x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
