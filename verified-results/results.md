# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T00:11:00.843800+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47585788633
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f3166ce4ca80153bc7cdb904991278b1473b1d4f (atomic ledger/results publication)
**Ledger generation:** 3180 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 4.919 | 77.426 | 56.668 | +0.82% | +1.15% | 4.30x | 8.1 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 832.96 | 76.224 | 56.592 | +0.78% | +0.93% | 2.78x | 7.7 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5649 | 69.245 | 58.096 | +0.70% | +1.14% | 1.54x | 3.5 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DRV/USD | 0.333 | 64.556 | 45.158 | +1.04% | +0.88% | 7.17x | 4.2 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | BNB/USD | 426.11 | 62.419 | 55.165 | +0.32% | +0.56% | 1.44x | 1.6 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.06983 | 62.322 | 50.533 | +0.84% | +1.84% | 1.26x | 5.7 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DCR/USD | 9.062 | 61.143 | 39.099 | +1.24% | +1.41% | 10.99x | 3.3 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XLM/USD | 0.118318 | 59.705 | 56.859 | +0.82% | +0.88% | 0.85x | 7.8 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5117 | 59.290 | 39.952 | +0.55% | +0.87% | 3.29x | 3.9 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1333.56 | 59.130 | 57.952 | +0.43% | +0.68% | 0.78x | 0.1 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.037e-06 | 56.883 | 57.971 | +1.03% | +1.37% | 0.21x | 6.6 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.05377 | 54.801 | 58.511 | +1.03% | +0.53% | 0.37x | 7.4 | 2026-12-06T00:10:52.371127+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HBAR/USD | 58.511 | 0.05377 | +0.53% | 0.37x |
| 2 | SUI/USD | 58.096 | 0.5649 | +1.14% | 1.54x |
| 3 | PEPE/USD | 57.971 | 3.037e-06 | +1.37% | 0.21x |
| 4 | ETH/USD | 57.952 | 1333.56 | +0.68% | 0.78x |
| 5 | XLM/USD | 56.859 | 0.118318 | +0.88% | 0.85x |
| 6 | INJ/USD | 56.668 | 4.919 | +1.15% | 4.30x |
| 7 | ZEC/USD | 56.592 | 832.96 | +0.93% | 2.78x |
| 8 | BNB/USD | 55.165 | 426.11 | +0.56% | 1.44x |
| 9 | CC/USD | 50.533 | 0.06983 | +1.84% | 1.26x |
| 10 | DRV/USD | 45.158 | 0.333 | +0.88% | 7.17x |
| 11 | DOT/USD | 39.952 | 0.5117 | +0.87% | 3.29x |
| 12 | DCR/USD | 39.099 | 9.062 | +1.41% | 10.99x |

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

- Persisted scans: 3180; predictions: 29121; observations: 1928606.
- Matured sampled outcomes across 1/6/24/48h: 81160; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 439 (sampled only; not a success-rate estimate).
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

**Writer:** 47585788633 · **Generation:** 3180 · **Legacy run:** 47585788633
**Main quote time:** 2026-12-06T00:11:00.843800+00:00 · **Legacy report time:** 2026-12-06T00:11:36.416576+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 4.919 | 77.43 | +1.15% | 4.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 832.96 | 76.22 | +0.93% | 2.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5649 | 69.25 | +1.14% | 1.54x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | DRV/USD | 0.333 | 64.56 | +0.88% | 7.17x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | BNB/USD ⭐ | 426.11 | 62.42 | +0.56% | 1.44x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.06983 | 62.32 | +1.84% | 1.26x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | DCR/USD | 9.062 | 61.14 | +1.41% | 10.99x | STRONG 86/100 | HIGH 60/100 | Watch |
| 8 | XLM/USD | 0.118318 | 59.70 | +0.88% | 0.85x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | DOT/USD | 0.5117 | 59.29 | +0.87% | 3.29x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD | 1333.56 | 59.13 | +0.68% | 0.78x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.037e-06 | 56.88 | +1.37% | 0.21x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.05377 | 54.80 | +0.53% | 0.37x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 250.83 | 62.53 | +2.17% | 1.75x | 16646 | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD ⭐ | 4.91 | 58.86 | +1.15% | 4.30x | 26114 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5647 | 58.44 | +1.14% | 1.54x | 28411 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 832.96 | 56.21 | +0.93% | 2.78x | 66500 | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 5 | BNB/USD ⭐ | 426.11 | 53.83 | +0.56% | 1.44x | 17926 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, ZEC/USD, SUI/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
