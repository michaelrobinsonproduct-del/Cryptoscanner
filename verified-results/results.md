# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:34:23.326459+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48205271191
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 787a941ebb9ef086d040dc54d173c3bc56ec8732 (atomic ledger/results publication)
**Ledger generation:** 3480 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04188 | 73.871 | 58.672 | +4.00% | +0.92% | 2.06x | 4.8 | 2026-12-09T01:34:18.908024+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47498 | 62.928 | 58.012 | +0.43% | -0.00% | 1.49x | 0.0 | 2026-12-09T01:34:18.908024+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 59.88 | 55.663 | 56.511 | +0.34% | -0.08% | 0.96x | 1.7 | 2026-12-09T01:34:18.908024+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | INJ/USD | 5.09 | 40.307 | 38.758 | +0.47% | -0.06% | 1.18x | 5.9 | 2026-12-09T01:34:18.908024+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.74035 | 39.321 | 38.322 | +0.37% | +0.16% | 1.02x | 16.8 | 2026-12-09T01:34:18.908024+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 58.672 | 0.04188 | +0.92% | 2.06x |
| 2 | XBT/USD | 58.012 | 47498 | -0.00% | 1.49x |
| 3 | SOL/USD | 56.511 | 59.88 | -0.08% | 0.96x |
| 4 | INJ/USD | 38.758 | 5.09 | -0.06% | 1.18x |
| 5 | DGAI/USD | 38.322 | 0.74035 | +0.16% | 1.02x |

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

- Persisted scans: 3480; predictions: 32651; observations: 2109777.
- Matured sampled outcomes across 1/6/24/48h: 92330; gap abstentions: 35233. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48205271191 · **Generation:** 3480 · **Legacy run:** 48205271191
**Main quote time:** 2026-12-09T01:34:23.326459+00:00 · **Legacy report time:** 2026-12-09T01:34:59.366842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04188 | 73.87 | +0.92% | 2.06x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XBT/USD | 47498 | 62.93 | -0.00% | 1.49x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 59.88 | 55.66 | -0.08% | 0.96x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | INJ/USD | 5.09 | 40.31 | -0.06% | 1.18x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 5 | DGAI/USD ⭐ | 0.74035 | 39.32 | +0.16% | 1.02x | MODERATE 50/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04183 | 82.75 | +0.92% | 2.06x | 8633 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | HBAR/USD | 0.04763 | 37.20 | +0.32% | 1.34x | 5927 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.74063 | 35.92 | +0.16% | 1.02x | 30607 | WEAK 43/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** APE/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
