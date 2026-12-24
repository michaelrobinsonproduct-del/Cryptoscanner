# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T04:50:26.405167+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51511626584
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74a74816dd2bf09a36b9e112b92d1cd17c09c8e7 (atomic ledger/results publication)
**Ledger generation:** 5236 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 171.0007 | 75.553 | 60.403 | +1.32% | +0.03% | 3.60x | 7.7 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 68.45 | 71.690 | 57.557 | +0.47% | -0.01% | 2.42x | 1.5 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47126.5 | 71.472 | 56.805 | +0.26% | -0.07% | 2.79x | 0.0 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08106 | 67.981 | 50.252 | +2.61% | +0.55% | 3.91x | 7.4 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XRP/USD | 0.7788 | 64.116 | 58.903 | +0.59% | -0.16% | 1.60x | 0.4 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1529.11 | 61.693 | 57.061 | +0.30% | -0.08% | 1.50x | 0.1 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LINK/USD | 7.7373 | 53.093 | 39.212 | +0.34% | -0.05% | 2.41x | 3.2 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16337 | 52.120 | 41.895 | +1.10% | -0.95% | 2.55x | 9.8 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | UNI/USD | 4.3807 | 51.654 | 37.053 | +0.52% | -0.08% | 2.72x | 4.1 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XDG/USD | 0.049921 | 50.104 | 57.535 | +0.37% | -0.05% | 0.28x | 0.1 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.65196 | 40.768 | 39.611 | +0.29% | -0.01% | 1.12x | 0.8 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.285084 | 36.702 | 40.723 | +0.27% | -0.01% | 0.60x | 1.9 | 2026-12-24T04:50:21.215214+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 60.403 | 171.0007 | +0.03% | 3.60x |
| 2 | XRP/USD | 58.903 | 0.7788 | -0.16% | 1.60x |
| 3 | HYPE/USD | 57.557 | 68.45 | -0.01% | 2.42x |
| 4 | XDG/USD | 57.535 | 0.049921 | -0.05% | 0.28x |
| 5 | ETH/USD | 57.061 | 1529.11 | -0.08% | 1.50x |
| 6 | XBT/USD | 56.805 | 47126.5 | -0.07% | 2.79x |
| 7 | CC/USD | 50.252 | 0.08106 | +0.55% | 3.91x |
| 8 | ONDO/USD | 41.895 | 0.16337 | -0.95% | 2.55x |
| 9 | TRX/USD | 40.723 | 0.285084 | -0.01% | 0.60x |
| 10 | AUD/USD | 39.611 | 0.65196 | -0.01% | 1.12x |
| 11 | LINK/USD | 39.212 | 7.7373 | -0.05% | 2.41x |
| 12 | UNI/USD | 37.053 | 4.3807 | -0.08% | 2.72x |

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

- Persisted scans: 5236; predictions: 50574; observations: 3162121.
- Matured sampled outcomes across 1/6/24/48h: 149324; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1086 (sampled only; not a success-rate estimate).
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

**Writer:** 51511626584 · **Generation:** 5236 · **Legacy run:** 51511626584
**Main quote time:** 2026-12-24T04:50:26.405167+00:00 · **Legacy report time:** 2026-12-24T04:51:24.174141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 171.0007 | 75.55 | +0.03% | 3.60x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 68.45 | 71.69 | -0.01% | 2.42x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 47126.5 | 71.47 | -0.07% | 2.79x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.08106 | 67.98 | +0.55% | 3.91x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 5 | XRP/USD | 0.7788 | 64.12 | -0.16% | 1.60x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1529.11 | 61.69 | -0.08% | 1.50x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | LINK/USD | 7.7373 | 53.09 | -0.05% | 2.41x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | ONDO/USD | 0.16337 | 52.12 | -0.95% | 2.55x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | UNI/USD | 4.3807 | 51.65 | -0.08% | 2.72x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | XDG/USD | 0.049921 | 50.10 | -0.05% | 0.28x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AUD/USD | 0.65196 | 40.77 | -0.01% | 1.12x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.285084 | 36.70 | -0.01% | 0.60x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0812 | 71.20 | +0.55% | 3.91x | 5656 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
