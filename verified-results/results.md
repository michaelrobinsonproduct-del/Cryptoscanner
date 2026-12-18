# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T16:02:10.851243+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50331820784
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5797905cf95163418c8826d15571db5de3e3138b (atomic ledger/results publication)
**Ledger generation:** 4599 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.647 | 102.178 | 83.689 | +5.98% | +1.59% | 2.05x | 18.8 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1493.47 | 95.757 | 81.228 | +4.04% | +1.53% | 1.69x | 4.2 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5765 | 88.781 | 76.472 | +3.32% | +1.12% | 1.67x | 3.5 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | MON/USD | 0.0085 | 87.921 | 86.413 | +6.65% | +1.08% | 0.61x | 23.5 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.05 | 84.037 | 81.138 | +4.06% | +1.32% | 0.63x | 4.6 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LINK/USD | 7.75671 | 78.197 | 76.692 | +4.13% | +0.95% | 0.68x | 10.1 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10522 | 77.258 | 70.490 | +3.10% | +1.67% | 0.84x | 12.4 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 56.24 | 75.767 | 56.735 | +0.37% | +0.81% | 4.10x | 1.8 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | NEAR/USD | 2.3026 | 74.677 | 75.900 | +3.26% | +0.63% | 0.56x | 3.9 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0467921 | 72.057 | 69.536 | +2.56% | +1.14% | 0.68x | 0.4 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 45318.1 | 65.788 | 63.486 | +1.21% | +0.97% | 0.75x | 0.0 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76503 | 59.330 | 58.346 | +0.49% | +0.98% | 0.61x | 0.1 | 2026-12-18T16:02:02.444680+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 86.413 | 0.0085 | +1.08% | 0.61x |
| 2 | VVV/USD | 83.689 | 27.647 | +1.59% | 2.05x |
| 3 | ETH/USD | 81.228 | 1493.47 | +1.53% | 1.69x |
| 4 | HYPE/USD | 81.138 | 65.05 | +1.32% | 0.63x |
| 5 | LINK/USD | 76.692 | 7.75671 | +0.95% | 0.68x |
| 6 | SUI/USD | 76.472 | 0.5765 | +1.12% | 1.67x |
| 7 | NEAR/USD | 75.900 | 2.3026 | +0.63% | 0.56x |
| 8 | ALGO/USD | 70.490 | 0.10522 | +1.67% | 0.84x |
| 9 | XDG/USD | 69.536 | 0.0467921 | +1.14% | 0.68x |
| 10 | XBT/USD | 63.486 | 45318.1 | +0.97% | 0.75x |
| 11 | XRP/USD | 58.346 | 0.76503 | +0.98% | 0.61x |
| 12 | SOL/USD | 56.735 | 56.24 | +0.81% | 4.10x |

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

- Persisted scans: 4599; predictions: 45052; observations: 2779337.
- Matured sampled outcomes across 1/6/24/48h: 134592; gap abstentions: 41662. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50331820784 · **Generation:** 4599 · **Legacy run:** 50331820784
**Main quote time:** 2026-12-18T16:02:10.851243+00:00 · **Legacy report time:** 2026-12-18T16:02:53.620945+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.647 | 102.18 | +1.59% | 2.05x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1493.47 | 95.76 | +1.53% | 1.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5765 | 88.78 | +1.12% | 1.67x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD | 0.0085 | 87.92 | +1.08% | 0.61x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 5 | HYPE/USD | 65.05 | 84.04 | +1.32% | 0.63x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 6 | LINK/USD | 7.75671 | 78.20 | +0.95% | 0.68x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 7 | ALGO/USD | 0.10522 | 77.26 | +1.67% | 0.84x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 56.24 | 75.77 | +0.81% | 4.10x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 9 | NEAR/USD | 2.3026 | 74.68 | +0.63% | 0.56x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0467921 | 72.06 | +1.14% | 0.68x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 45318.1 | 65.79 | +0.97% | 0.75x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.76503 | 59.33 | +0.98% | 0.61x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1489.91 | 100.00 | +1.53% | 1.69x | 54177 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 27.683 | 92.26 | +1.59% | 2.05x | 8967 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5755 | 92.20 | +1.12% | 1.67x | 7501 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD | 1.1005 | 79.58 | +1.67% | 1.79x | 3384 | STRONG 70/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** VVV/USD, ETH/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
