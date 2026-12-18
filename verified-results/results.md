# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T08:26:00.218079+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50255729704
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6ab34bf0600b63fe12cafa75b81843149143973 (atomic ledger/results publication)
**Ledger generation:** 4572 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00858 | 79.597 | 84.611 | +7.65% | -0.47% | 0.73x | 23.3 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 2.2563 | 76.415 | 62.211 | +1.19% | -0.16% | 5.18x | 2.2 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0460708 | 75.198 | 59.141 | +0.98% | +0.41% | 2.40x | 1.0 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10491 | 73.396 | 68.819 | +2.79% | +0.76% | 1.08x | 11.5 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.8e-06 | 70.557 | 55.273 | +1.33% | +0.63% | 2.21x | 2.6 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.56865 | 66.222 | 65.871 | +1.60% | -0.25% | 1.16x | 0.7 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XMR/USD | 363.2 | 63.981 | 62.380 | +1.53% | -0.43% | 1.38x | 6.6 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2234 | 61.768 | 48.549 | +0.95% | -0.36% | 3.24x | 4.5 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRX/USD | 0.280194 | 59.822 | 45.086 | +0.71% | -0.05% | 2.83x | 1.4 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07392 | 56.917 | 45.742 | +1.00% | -0.20% | 2.22x | 1.4 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 63.13 | 55.499 | 61.151 | +0.99% | +0.08% | 0.40x | 1.6 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.577 | 54.873 | 44.565 | +1.30% | +0.12% | 1.97x | 3.5 | 2026-12-18T08:25:52.510915+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.611 | 0.00858 | -0.47% | 0.73x |
| 2 | ALGO/USD | 68.819 | 0.10491 | +0.76% | 1.08x |
| 3 | LINK/USD | 65.871 | 7.56865 | -0.25% | 1.16x |
| 4 | XMR/USD | 62.380 | 363.2 | -0.43% | 1.38x |
| 5 | NEAR/USD | 62.211 | 2.2563 | -0.16% | 5.18x |
| 6 | HYPE/USD | 61.151 | 63.13 | +0.08% | 0.40x |
| 7 | XDG/USD | 59.141 | 0.0460708 | +0.41% | 2.40x |
| 8 | PEPE/USD | 55.273 | 3.8e-06 | +0.63% | 2.21x |
| 9 | WLD/USD | 48.549 | 0.2234 | -0.36% | 3.24x |
| 10 | CC/USD | 45.742 | 0.07392 | -0.20% | 2.22x |
| 11 | TRX/USD | 45.086 | 0.280194 | -0.05% | 2.83x |
| 12 | DOT/USD | 44.565 | 0.577 | +0.12% | 1.97x |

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

- Persisted scans: 4572; predictions: 44733; observations: 2763127.
- Matured sampled outcomes across 1/6/24/48h: 133652; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50255729704 · **Generation:** 4572 · **Legacy run:** 50255729704
**Main quote time:** 2026-12-18T08:26:00.218079+00:00 · **Legacy report time:** 2026-12-18T08:26:26.581771+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00858 | 79.60 | -0.47% | 0.73x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 2 | NEAR/USD | 2.2563 | 76.41 | -0.16% | 5.18x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0460708 | 75.20 | +0.41% | 2.40x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10491 | 73.40 | +0.76% | 1.08x | STRONG 77/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.8e-06 | 70.56 | +0.63% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 7.56865 | 66.22 | -0.25% | 1.16x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | XMR/USD | 363.2 | 63.98 | -0.43% | 1.38x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | WLD/USD | 0.2234 | 61.77 | -0.36% | 3.24x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | TRX/USD | 0.280194 | 59.82 | -0.05% | 2.83x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.07392 | 56.92 | -0.20% | 2.22x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 63.13 | 55.50 | +0.08% | 0.40x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.577 | 54.87 | +0.12% | 1.97x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10491 | 73.10 | +0.76% | 1.08x | 11213 | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.8e-06 | 59.57 | +0.63% | 2.21x | 5722 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
