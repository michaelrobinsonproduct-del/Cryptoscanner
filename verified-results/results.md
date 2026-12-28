# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T01:01:49.558998+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52198308212
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ca01a01505e9cfc969bb5d4d3439ef92e91cc610 (atomic ledger/results publication)
**Ledger generation:** 5622 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2027 | 60.546 | 43.322 | +0.33% | +0.93% | 2.26x | 4.1 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0481513 | 56.178 | 57.224 | +0.32% | +0.00% | 0.89x | 0.0 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XMR/USD | 401.63 | 49.985 | 47.044 | +0.50% | +0.12% | 1.23x | 23.0 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03935 | 46.753 | 47.277 | +0.43% | +0.28% | 0.81x | 2.5 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.7159 | 45.255 | 42.780 | +0.42% | +0.37% | 1.06x | 6.4 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02314 | 42.649 | 35.005 | +0.78% | +0.92% | 1.31x | 8.7 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 7 | ENA/USD | 0.126 | 33.359 | 36.993 | +0.32% | +1.12% | 0.08x | 7.9 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | RIVER/USD | 1.3527 | 28.241 | 33.937 | +1.63% | +0.33% | 0.26x | 20.0 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00889 | 24.757 | 31.335 | +1.25% | +0.11% | 0.29x | 22.5 | 2026-12-28T01:01:42.827988+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 57.224 | 0.0481513 | +0.00% | 0.89x |
| 2 | NIGHT/USD | 47.277 | 0.03935 | +0.28% | 0.81x |
| 3 | XMR/USD | 47.044 | 401.63 | +0.12% | 1.23x |
| 4 | NEAR/USD | 43.322 | 2.2027 | +0.93% | 2.26x |
| 5 | DGAI/USD | 42.780 | 0.7159 | +0.37% | 1.06x |
| 6 | ENA/USD | 36.993 | 0.126 | +1.12% | 0.08x |
| 7 | KAS/USD | 35.005 | 0.02314 | +0.92% | 1.31x |
| 8 | RIVER/USD | 33.937 | 1.3527 | +0.33% | 0.26x |
| 9 | MON/USD | 31.335 | 0.00889 | +0.11% | 0.29x |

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

- Persisted scans: 5622; predictions: 54268; observations: 3394983.
- Matured sampled outcomes across 1/6/24/48h: 164931; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52198308212 · **Generation:** 5622 · **Legacy run:** 52198308212
**Main quote time:** 2026-12-28T01:01:49.558998+00:00 · **Legacy report time:** 2026-12-28T01:02:24.264973+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2027 | 60.55 | +0.93% | 2.26x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0481513 | 56.18 | +0.00% | 0.89x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD ⭐ | 401.63 | 49.98 | +0.12% | 1.23x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 4 | NIGHT/USD | 0.03935 | 46.75 | +0.28% | 0.81x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.7159 | 45.25 | +0.37% | 1.06x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | KAS/USD | 0.02314 | 42.65 | +0.92% | 1.31x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 7 | ENA/USD | 0.126 | 33.36 | +1.12% | 0.08x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | RIVER/USD | 1.3527 | 28.24 | +0.33% | 0.26x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 9 | MON/USD | 0.00889 | 24.76 | +0.11% | 0.29x | WEAK 22/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 59.85 | 57.32 | +0.23% | 2.54x | 24169 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.2065 | 45.14 | +0.93% | 2.26x | 8284 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.10246 | 44.82 | +0.15% | 12.33x | 6443 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 401.79 | 44.82 | +0.12% | 1.23x | 10029 | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 5 | ADA/USD | 0.124056 | 37.18 | +0.29% | 1.65x | 6357 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.71577 | 36.01 | +0.37% | 1.06x | 40372 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, XMR/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
