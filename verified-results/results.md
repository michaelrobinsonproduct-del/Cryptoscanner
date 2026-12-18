# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T22:01:55.291418+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50395523592
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc8184fc2738b4d5d392e7b7cbc2c3efd59cd611 (atomic ledger/results publication)
**Ledger generation:** 4621 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1529.72 | 119.975 | 96.797 | +6.57% | +1.64% | 5.31x | 6.4 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5932 | 118.881 | 97.473 | +6.31% | +1.28% | 3.07x | 3.4 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.3682 | 115.936 | 92.960 | +6.21% | +1.60% | 3.25x | 11.0 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 29.069 | 109.560 | 92.939 | +11.44% | +2.27% | 1.53x | 14.1 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 7.83326 | 108.736 | 88.725 | +5.16% | +1.00% | 4.12x | 4.7 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | UNI/USD | 4.3906 | 104.024 | 79.670 | +10.49% | +1.87% | 5.51x | 13.7 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 58.15 | 101.714 | 80.626 | +3.78% | +1.22% | 3.44x | 1.7 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0481152 | 101.475 | 81.275 | +5.46% | +1.04% | 16.32x | 4.4 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 66.21 | 101.437 | 94.922 | +5.92% | +0.67% | 1.32x | 3.0 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 45994.2 | 91.651 | 74.045 | +2.72% | +0.52% | 3.07x | 0.0 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | MON/USD | 0.00882 | 91.475 | 83.558 | +10.66% | +0.68% | 1.45x | 22.7 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 12 | LTC/USD | 42.14 | 90.449 | 71.742 | +2.73% | +0.74% | 3.37x | 4.7 | 2026-12-18T22:01:46.799014+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 97.473 | 0.5932 | +1.28% | 3.07x |
| 2 | ETH/USD | 96.797 | 1529.72 | +1.64% | 5.31x |
| 3 | HYPE/USD | 94.922 | 66.21 | +0.67% | 1.32x |
| 4 | NEAR/USD | 92.960 | 2.3682 | +1.60% | 3.25x |
| 5 | VVV/USD | 92.939 | 29.069 | +2.27% | 1.53x |
| 6 | LINK/USD | 88.725 | 7.83326 | +1.00% | 4.12x |
| 7 | MON/USD | 83.558 | 0.00882 | +0.68% | 1.45x |
| 8 | XDG/USD | 81.275 | 0.0481152 | +1.04% | 16.32x |
| 9 | SOL/USD | 80.626 | 58.15 | +1.22% | 3.44x |
| 10 | UNI/USD | 79.670 | 4.3906 | +1.87% | 5.51x |
| 11 | XBT/USD | 74.045 | 45994.2 | +0.52% | 3.07x |
| 12 | LTC/USD | 71.742 | 42.14 | +0.74% | 3.37x |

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

- Persisted scans: 4621; predictions: 45316; observations: 2792581.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42491. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50395523592 · **Generation:** 4621 · **Legacy run:** 50395523592
**Main quote time:** 2026-12-18T22:01:55.291418+00:00 · **Legacy report time:** 2026-12-18T22:02:33.811710+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1529.72 | 119.97 | +1.64% | 5.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5932 | 118.88 | +1.28% | 3.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.3682 | 115.94 | +1.60% | 3.25x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 29.069 | 109.56 | +2.27% | 1.53x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.83326 | 108.74 | +1.00% | 4.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD | 4.3906 | 104.02 | +1.87% | 5.51x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 58.15 | 101.71 | +1.22% | 3.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD ⭐ | 0.0481152 | 101.48 | +1.04% | 16.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD ⭐ | 66.21 | 101.44 | +0.67% | 1.32x | STRONG 100/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD ⭐ | 45994.2 | 91.65 | +0.52% | 3.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | MON/USD | 0.00882 | 91.47 | +0.68% | 1.45x | STRONG 81/100 | HIGH 67/100 | Watch |
| 12 | LTC/USD | 42.14 | 90.45 | +0.74% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1530.09 | 100.00 | +1.64% | 5.31x | 54996 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.3693 | 100.00 | +1.60% | 3.25x | 14223 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.17 | 100.00 | +1.22% | 3.44x | 38865 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.594 | 100.00 | +1.28% | 3.07x | 7014 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0481167 | 98.48 | +1.04% | 16.32x | 7136 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 7.84028 | 96.01 | +1.00% | 4.12x | 6439 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 46016.7 | 94.81 | +0.52% | 3.07x | 181346 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ENA/USD | 0.1225 | 94.59 | +2.76% | 5.76x | 5009 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 9 | HYPE/USD ⭐ | 66.26 | 94.22 | +0.67% | 1.32x | 16235 | STRONG 100/100 | HIGH 55/100 | Watch |
| 10 | VVV/USD ⭐ | 29.086 | 93.92 | +2.27% | 1.53x | 11310 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 11 | ADA/USD | 0.13161 | 89.28 | +0.98% | 23.22x | 8200 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | TAO/USD | 164.6142 | 88.82 | +0.73% | 2.01x | 8909 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SUI/USD, NEAR/USD, VVV/USD, LINK/USD, SOL/USD, XDG/USD, HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
