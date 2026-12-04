# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T05:24:21.506750+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47273027658
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fa09937f68a80ebaf6fb04403eff5cadb252e08d (atomic ledger/results publication)
**Ledger generation:** 2956 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09687 | 92.864 | 72.472 | +3.09% | +1.08% | 2.57x | 8.3 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEARL/USD | 1.573 | 53.482 | 50.913 | +1.09% | +0.11% | 1.20x | 6.4 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8236 | 43.626 | 43.407 | +0.62% | +1.44% | 0.30x | 6.1 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRIA/USD | 0.002607 | 43.471 | 42.703 | +3.91% | +0.78% | 0.69x | 30.7 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | WEAK 42/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | SPX/USD | 0.2671 | 36.767 | 32.651 | +0.41% | +0.23% | 1.30x | 11.2 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1354 | 33.407 | 26.961 | +0.30% | +0.00% | 1.64x | 14.8 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |
| 7 | CT/USD | 0.1437 | 25.474 | 30.877 | +1.34% | -0.69% | 0.81x | 20.8 | 2026-12-04T05:24:18.656118+00:00 | Not calibrated | WEAK 8/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.472 | 0.09687 | +1.08% | 2.57x |
| 2 | PEARL/USD | 50.913 | 1.573 | +0.11% | 1.20x |
| 3 | TRUMP/USD | 43.407 | 0.8236 | +1.44% | 0.30x |
| 4 | TRIA/USD | 42.703 | 0.002607 | +0.78% | 0.69x |
| 5 | SPX/USD | 32.651 | 0.2671 | +0.23% | 1.30x |
| 6 | CT/USD | 30.877 | 0.1437 | -0.69% | 0.81x |
| 7 | WIF/USD | 26.961 | 0.1354 | +0.00% | 1.64x |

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

- Persisted scans: 2956; predictions: 27044; observations: 1793165.
- Matured sampled outcomes across 1/6/24/48h: 74449; gap abstentions: 29378. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47273027658 · **Generation:** 2956 · **Legacy run:** 47273027658
**Main quote time:** 2026-12-04T05:24:21.506750+00:00 · **Legacy report time:** 2026-12-04T05:25:14.882583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09687 | 92.86 | +1.08% | 2.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.573 | 53.48 | +0.11% | 1.20x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8236 | 43.63 | +1.44% | 0.30x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRIA/USD | 0.002607 | 43.47 | +0.78% | 0.69x | WEAK 42/100 | EXTREME 94/100 | Do nothing |
| 5 | SPX/USD | 0.2671 | 36.77 | +0.23% | 1.30x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 6 | WIF/USD ⭐ | 0.1354 | 33.41 | +0.00% | 1.64x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 7 | CT/USD | 0.1437 | 25.47 | -0.69% | 0.81x | WEAK 8/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09687 | 88.87 | +2.10% | 3.86x | 54248 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.573 | 45.94 | +0.08% | 1.20x | 17780 | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8238 | 42.48 | +1.62% | 1.05x | 7897 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | MON/USD | 0.0086 | 35.91 | +1.42% | 1.43x | 6741 | MODERATE 53/100 | HIGH 67/100 | Watch |
| 5 | WIF/USD ⭐ | 0.1354 | 27.34 | +0.15% | 1.83x | 2239 | MODERATE 54/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ALGO/USD, PEARL/USD, TRUMP/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
