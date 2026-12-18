# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T04:26:50.164964+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50223799489
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05f9b9a5e967ff550f1ba15bf1204f55c4af2a27 (atomic ledger/results publication)
**Ledger generation:** 4555 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2286 | 76.988 | 62.207 | +3.30% | -0.04% | 2.95x | 8.8 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2496 | 74.215 | 59.438 | +0.89% | -0.04% | 3.03x | 3.6 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.52151 | 74.086 | 59.584 | +0.97% | -0.10% | 6.27x | 4.4 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00814 | 73.848 | 58.001 | +2.13% | +0.99% | 2.09x | 12.3 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.117 | 64.619 | 55.537 | +1.30% | +0.34% | 1.74x | 17.1 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5767 | 60.659 | 47.127 | +1.25% | -0.29% | 6.18x | 3.5 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STX/USD | 0.1844 | 60.641 | 71.573 | +5.73% | -0.49% | 0.15x | 5.4 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5646 | 58.483 | 62.394 | +1.18% | +0.00% | 0.61x | 1.8 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0457577 | 54.877 | 53.940 | +0.29% | -0.01% | 1.10x | 0.9 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AUD/USD | 0.6463 | 54.368 | 40.639 | +0.27% | -0.01% | 2.38x | 1.9 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7637 | 53.846 | 57.123 | +0.31% | -0.14% | 0.74x | 0.1 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03548 | 51.309 | 53.660 | +1.37% | +0.06% | 0.74x | 5.6 | 2026-12-18T04:26:43.825259+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STX/USD | 71.573 | 0.1844 | -0.49% | 0.15x |
| 2 | SUI/USD | 62.394 | 0.5646 | +0.00% | 0.61x |
| 3 | WLD/USD | 62.207 | 0.2286 | -0.04% | 2.95x |
| 4 | LINK/USD | 59.584 | 7.52151 | -0.10% | 6.27x |
| 5 | NEAR/USD | 59.438 | 2.2496 | -0.04% | 3.03x |
| 6 | MON/USD | 58.001 | 0.00814 | +0.99% | 2.09x |
| 7 | XRP/USD | 57.123 | 0.7637 | -0.14% | 0.74x |
| 8 | ENA/USD | 55.537 | 0.117 | +0.34% | 1.74x |
| 9 | XDG/USD | 53.940 | 0.0457577 | -0.01% | 1.10x |
| 10 | NIGHT/USD | 53.660 | 0.03548 | +0.06% | 0.74x |
| 11 | DOT/USD | 47.127 | 0.5767 | -0.29% | 6.18x |
| 12 | AUD/USD | 40.639 | 0.6463 | -0.01% | 2.38x |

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

- Persisted scans: 4555; predictions: 44531; observations: 2752944.
- Matured sampled outcomes across 1/6/24/48h: 132815; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50223799489 · **Generation:** 4555 · **Legacy run:** 50223799489
**Main quote time:** 2026-12-18T04:26:50.164964+00:00 · **Legacy report time:** 2026-12-18T04:27:27.110098+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2286 | 76.99 | -0.04% | 2.95x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.2496 | 74.22 | -0.04% | 3.03x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.52151 | 74.09 | -0.10% | 6.27x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | MON/USD ⭐ | 0.00814 | 73.85 | +0.99% | 2.09x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 5 | ENA/USD | 0.117 | 64.62 | +0.34% | 1.74x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD | 0.5767 | 60.66 | -0.29% | 6.18x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | STX/USD | 0.1844 | 60.64 | -0.49% | 0.15x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |
| 8 | SUI/USD | 0.5646 | 58.48 | +0.00% | 0.61x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0457577 | 54.88 | -0.01% | 1.10x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | AUD/USD | 0.6463 | 54.37 | -0.01% | 2.38x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.7637 | 53.85 | -0.14% | 0.74x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NIGHT/USD | 0.03548 | 51.31 | +0.06% | 0.74x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00814 | 66.46 | +0.99% | 2.09x | 9699 | STRONG 93/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
