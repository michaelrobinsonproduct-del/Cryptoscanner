# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T07:45:41.933231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48948097795
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db4f5140054f87aec0f1b9057ac97049e7b4fa92 (atomic ledger/results publication)
**Ledger generation:** 3879 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1307 | 84.031 | 72.591 | +9.37% | +0.85% | 1.72x | 7.6 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 744.75 | 76.815 | 80.410 | +3.88% | -0.29% | 0.78x | 3.5 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LINK/USD | 7.26232 | 71.468 | 56.476 | +0.48% | -0.00% | 3.97x | 1.6 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.96 | 68.893 | 62.324 | +1.17% | +0.00% | 1.66x | 1.7 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1461.03 | 66.692 | 60.875 | +0.84% | -0.10% | 1.63x | 0.1 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47547.5 | 65.224 | 64.159 | +1.31% | -0.09% | 1.15x | 0.0 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 60.34 | 63.306 | 60.374 | +0.89% | -0.15% | 1.37x | 1.7 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77979 | 60.610 | 60.026 | +0.74% | -0.05% | 1.08x | 0.3 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRX/USD | 0.269601 | 60.240 | 46.713 | +0.73% | +0.01% | 2.35x | 1.2 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0476811 | 58.945 | 53.240 | +0.85% | -0.17% | 1.66x | 0.5 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.5771 | 57.181 | 57.058 | +0.43% | +0.28% | 0.87x | 1.9 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.125688 | 56.610 | 46.987 | +0.47% | +0.12% | 1.90x | 5.4 | 2026-12-12T07:45:33.737927+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.410 | 744.75 | -0.29% | 0.78x |
| 2 | PONS/USD | 72.591 | 0.1307 | +0.85% | 1.72x |
| 3 | XBT/USD | 64.159 | 47547.5 | -0.09% | 1.15x |
| 4 | SOL/USD | 62.324 | 57.96 | +0.00% | 1.66x |
| 5 | ETH/USD | 60.875 | 1461.03 | -0.10% | 1.63x |
| 6 | HYPE/USD | 60.374 | 60.34 | -0.15% | 1.37x |
| 7 | XRP/USD | 60.026 | 0.77979 | -0.05% | 1.08x |
| 8 | NEAR/USD | 57.058 | 2.5771 | +0.28% | 0.87x |
| 9 | LINK/USD | 56.476 | 7.26232 | -0.00% | 3.97x |
| 10 | XDG/USD | 53.240 | 0.0476811 | -0.17% | 1.66x |
| 11 | ADA/USD | 46.987 | 0.125688 | +0.12% | 1.90x |
| 12 | TRX/USD | 46.713 | 0.269601 | +0.01% | 2.35x |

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

- Persisted scans: 3879; predictions: 36785; observations: 2347564.
- Matured sampled outcomes across 1/6/24/48h: 106318; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 791 (sampled only; not a success-rate estimate).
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

**Writer:** 48948097795 · **Generation:** 3879 · **Legacy run:** 48948097795
**Main quote time:** 2026-12-12T07:45:41.933231+00:00 · **Legacy report time:** 2026-12-12T07:46:20.214213+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1307 | 84.03 | +0.85% | 1.72x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD | 744.75 | 76.81 | -0.29% | 0.78x | WEAK 43/100 | HIGH 68/100 | Watch |
| 3 | LINK/USD | 7.26232 | 71.47 | -0.00% | 3.97x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.96 | 68.89 | +0.00% | 1.66x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1461.03 | 66.69 | -0.10% | 1.63x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47547.5 | 65.22 | -0.09% | 1.15x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 60.34 | 63.31 | -0.15% | 1.37x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.77979 | 60.61 | -0.05% | 1.08x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | TRX/USD | 0.269601 | 60.24 | +0.01% | 2.35x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0476811 | 58.95 | -0.17% | 1.66x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | NEAR/USD | 2.5771 | 57.18 | +0.28% | 0.87x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.125688 | 56.61 | +0.12% | 1.90x | MODERATE 63/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1307 | 76.27 | +0.85% | 1.72x | 4986 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | SYRUP/USD | 0.06997 | 71.69 | +0.42% | 1.18x | 2509 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
