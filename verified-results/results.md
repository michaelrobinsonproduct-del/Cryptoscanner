# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T09:46:22.810618+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50022786846
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 49edc609122ed4b29370ea44cc7d4ea37259c522 (atomic ledger/results publication)
**Ledger generation:** 4480 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.402 | 114.821 | 88.855 | +6.79% | +2.19% | 5.97x | 11.0 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 92.58 | 108.558 | 92.906 | +7.28% | +0.13% | 4.46x | 1.1 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ADA/USD | 0.1267 | 104.929 | 88.782 | +5.19% | +0.76% | 2.24x | 5.1 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | FARTCOIN/USD | 0.06872 | 95.543 | 81.632 | +9.34% | -0.22% | 3.17x | 10.2 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SUI/USD | 0.555 | 95.369 | 91.301 | +5.33% | +0.31% | 1.25x | 1.8 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 158.0979 | 94.210 | 83.738 | +4.55% | +0.12% | 1.99x | 4.9 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 56.48 | 88.114 | 84.234 | +4.30% | +0.09% | 1.34x | 1.8 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.43266 | 87.276 | 97.753 | +6.85% | -0.16% | 0.03x | 4.5 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0456338 | 85.841 | 69.777 | +3.66% | +0.21% | 2.53x | 0.3 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | HYPE/USD | 65.4 | 85.540 | 74.726 | +2.93% | +0.71% | 1.73x | 1.5 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | ETH/USD | 1408.82 | 84.734 | 80.728 | +3.68% | -0.15% | 1.47x | 0.1 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1097 | 80.566 | 87.554 | +7.23% | -0.63% | 0.62x | 18.2 | 2026-12-17T09:46:13.856093+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.753 | 7.43266 | -0.16% | 0.03x |
| 2 | AAVE/USD | 92.906 | 92.58 | +0.13% | 4.46x |
| 3 | SUI/USD | 91.301 | 0.555 | +0.31% | 1.25x |
| 4 | VVV/USD | 88.855 | 26.402 | +2.19% | 5.97x |
| 5 | ADA/USD | 88.782 | 0.1267 | +0.76% | 2.24x |
| 6 | ENA/USD | 87.554 | 0.1097 | -0.63% | 0.62x |
| 7 | SOL/USD | 84.234 | 56.48 | +0.09% | 1.34x |
| 8 | TAO/USD | 83.738 | 158.0979 | +0.12% | 1.99x |
| 9 | FARTCOIN/USD | 81.632 | 0.06872 | -0.22% | 3.17x |
| 10 | ETH/USD | 80.728 | 1408.82 | -0.15% | 1.47x |
| 11 | HYPE/USD | 74.726 | 65.4 | +0.71% | 1.73x |
| 12 | XDG/USD | 69.777 | 0.0456338 | +0.21% | 2.53x |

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

- Persisted scans: 4480; predictions: 43632; observations: 2708138.
- Matured sampled outcomes across 1/6/24/48h: 128667; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50022786846 · **Generation:** 4480 · **Legacy run:** 50022786846
**Main quote time:** 2026-12-17T09:46:22.810618+00:00 · **Legacy report time:** 2026-12-17T09:47:03.309774+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.402 | 114.82 | +2.19% | 5.97x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 92.58 | 108.56 | +0.13% | 4.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.1267 | 104.93 | +0.76% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | FARTCOIN/USD | 0.06872 | 95.54 | -0.22% | 3.17x | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | SUI/USD ⭐ | 0.555 | 95.37 | +0.31% | 1.25x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD ⭐ | 158.0979 | 94.21 | +0.12% | 1.99x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD ⭐ | 56.48 | 88.11 | +0.09% | 1.34x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.43266 | 87.28 | -0.16% | 0.03x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0456338 | 85.84 | +0.21% | 2.53x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 65.4 | 85.54 | +0.71% | 1.73x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 11 | ETH/USD | 1408.82 | 84.73 | -0.15% | 1.47x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.1097 | 80.57 | -0.63% | 0.62x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 92.74 | 100.00 | +0.13% | 4.46x | 6809 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 158.2596 | 99.00 | +0.12% | 1.99x | 8103 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 56.45 | 98.10 | +0.09% | 1.34x | 30424 | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | DOT/USD | 0.5605 | 97.76 | +0.41% | 18.02x | 12793 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.03368 | 95.18 | +0.54% | 4.74x | 20889 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.555 | 94.65 | +0.31% | 1.25x | 7707 | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.126336 | 94.54 | +0.76% | 2.24x | 9100 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XMR/USD | 358.24 | 91.16 | +1.12% | 1.87x | 10414 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 9 | HYPE/USD ⭐ | 65.4 | 89.11 | +0.71% | 1.73x | 16922 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** AAVE/USD, ADA/USD, SUI/USD, TAO/USD, SOL/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
