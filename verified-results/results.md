# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T21:52:35.312895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50164958678
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 314f7b020ada271069d87cbb025ef4ec04682543 (atomic ledger/results publication)
**Ledger generation:** 4528 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.12153 | 109.748 | 99.959 | +7.15% | +0.33% | 1.81x | 0.1 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0471056 | 108.202 | 93.484 | +7.00% | -0.06% | 43.40x | 4.4 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.879e-06 | 101.984 | 93.867 | +6.77% | +0.78% | 1.42x | 5.2 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ADA/USD | 0.13003 | 100.337 | 97.422 | +7.95% | -0.05% | 1.32x | 5.2 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XMR/USD | 370 | 99.758 | 99.865 | +7.69% | +0.45% | 0.76x | 0.3 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5773 | 97.763 | 99.134 | +9.57% | +0.07% | 0.83x | 1.7 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 45936 | 97.433 | 86.106 | +4.45% | +0.02% | 2.12x | 0.0 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 8 | QNT/USD | 119.63 | 96.839 | 83.964 | +6.42% | -0.43% | 3.89x | 2.5 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.64633 | 96.058 | 98.673 | +9.93% | -0.05% | 0.76x | 2.7 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10409 | 95.758 | 95.677 | +7.74% | +0.23% | 0.89x | 8.6 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ETH/USD | 1491.18 | 93.775 | 99.966 | +9.74% | -0.02% | 0.39x | 0.1 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 57.83 | 93.774 | 99.135 | +6.80% | -0.17% | 0.55x | 1.7 | 2026-12-17T21:52:27.137472+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1491.18 | -0.02% | 0.39x |
| 2 | XLM/USD | 99.959 | 0.12153 | +0.33% | 1.81x |
| 3 | XMR/USD | 99.865 | 370 | +0.45% | 0.76x |
| 4 | SOL/USD | 99.135 | 57.83 | -0.17% | 0.55x |
| 5 | SUI/USD | 99.134 | 0.5773 | +0.07% | 0.83x |
| 6 | LINK/USD | 98.673 | 7.64633 | -0.05% | 0.76x |
| 7 | ADA/USD | 97.422 | 0.13003 | -0.05% | 1.32x |
| 8 | ALGO/USD | 95.677 | 0.10409 | +0.23% | 0.89x |
| 9 | PEPE/USD | 93.867 | 3.879e-06 | +0.78% | 1.42x |
| 10 | XDG/USD | 93.484 | 0.0471056 | -0.06% | 43.40x |
| 11 | XBT/USD | 86.106 | 45936 | +0.02% | 2.12x |
| 12 | QNT/USD | 83.964 | 119.63 | -0.43% | 3.89x |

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

- Persisted scans: 4528; predictions: 44208; observations: 2736771.
- Matured sampled outcomes across 1/6/24/48h: 131394; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50164958678 · **Generation:** 4528 · **Legacy run:** 50164958678
**Main quote time:** 2026-12-17T21:52:35.312895+00:00 · **Legacy report time:** 2026-12-17T21:53:04.406416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12153 | 109.75 | +0.33% | 1.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0471056 | 108.20 | -0.06% | 43.40x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.879e-06 | 101.98 | +0.78% | 1.42x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ADA/USD | 0.13003 | 100.34 | -0.05% | 1.32x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | XMR/USD | 370 | 99.76 | +0.45% | 0.76x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.5773 | 97.76 | +0.07% | 0.83x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 45936 | 97.43 | +0.02% | 2.12x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | QNT/USD | 119.63 | 96.84 | -0.43% | 3.89x | STRONG 78/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 7.64633 | 96.06 | -0.05% | 0.76x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 10 | ALGO/USD | 0.10409 | 95.76 | +0.23% | 0.89x | STRONG 78/100 | HIGH 62/100 | Watch |
| 11 | ETH/USD | 1491.18 | 93.78 | -0.02% | 0.39x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 57.83 | 93.77 | -0.17% | 0.55x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.1216 | 100.00 | +0.33% | 1.81x | 9209 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.879e-06 | 91.58 | +0.78% | 1.42x | 7261 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
