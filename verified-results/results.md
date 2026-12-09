# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T14:56:25.076789+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48328600877
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77e01f1227cc2ac19919463dd4c0c9f13eae4feb (atomic ledger/results publication)
**Ledger generation:** 3556 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1520.23 | 121.945 | 96.941 | +6.43% | +2.00% | 3.89x | 6.1 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50600 | 121.266 | 98.784 | +6.99% | +1.50% | 4.31x | 2.4 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.82951 | 116.492 | 90.976 | +5.20% | +2.10% | 3.52x | 0.8 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0507921 | 111.707 | 87.416 | +4.67% | +1.86% | 5.45x | 0.6 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 7.6483 | 105.388 | 86.870 | +5.26% | +2.24% | 1.73x | 9.9 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 64.18 | 104.506 | 97.661 | +8.19% | +0.85% | 1.26x | 4.7 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.133046 | 103.973 | 81.337 | +4.33% | +1.53% | 11.16x | 8.0 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | AAVE/USD | 93.02 | 102.116 | 80.158 | +5.10% | +1.39% | 4.48x | 1.1 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 63.01 | 99.863 | 93.265 | +5.58% | +1.56% | 0.88x | 1.6 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 36.55 | 98.360 | 85.887 | +4.61% | +1.08% | 1.71x | 2.7 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | TAO/USD | 153.8363 | 96.754 | 73.680 | +2.97% | +1.61% | 7.37x | 3.1 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | CC/USD | 0.07297 | 81.891 | 76.113 | +7.55% | +0.90% | 1.13x | 8.2 | 2026-12-09T14:56:16.358534+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 98.784 | 50600 | +1.50% | 4.31x |
| 2 | HYPE/USD | 97.661 | 64.18 | +0.85% | 1.26x |
| 3 | ETH/USD | 96.941 | 1520.23 | +2.00% | 3.89x |
| 4 | SOL/USD | 93.265 | 63.01 | +1.56% | 0.88x |
| 5 | XRP/USD | 90.976 | 0.82951 | +2.10% | 3.52x |
| 6 | XDG/USD | 87.416 | 0.0507921 | +1.86% | 5.45x |
| 7 | LINK/USD | 86.870 | 7.6483 | +2.24% | 1.73x |
| 8 | LTC/USD | 85.887 | 36.55 | +1.08% | 1.71x |
| 9 | ADA/USD | 81.337 | 0.133046 | +1.53% | 11.16x |
| 10 | AAVE/USD | 80.158 | 93.02 | +1.39% | 4.48x |
| 11 | CC/USD | 76.113 | 0.07297 | +0.90% | 1.13x |
| 12 | TAO/USD | 73.680 | 153.8363 | +1.61% | 7.37x |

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

- Persisted scans: 3556; predictions: 33400; observations: 2155068.
- Matured sampled outcomes across 1/6/24/48h: 93847; gap abstentions: 36169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48328600877 · **Generation:** 3556 · **Legacy run:** 48328600877
**Main quote time:** 2026-12-09T14:56:25.076789+00:00 · **Legacy report time:** 2026-12-09T14:56:54.693811+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1520.23 | 121.94 | +2.00% | 3.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50600 | 121.27 | +1.50% | 4.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.82951 | 116.49 | +2.10% | 3.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0507921 | 111.71 | +1.86% | 5.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.6483 | 105.39 | +2.24% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 64.18 | 104.51 | +0.85% | 1.26x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.133046 | 103.97 | +1.53% | 11.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | AAVE/USD ⭐ | 93.02 | 102.12 | +1.39% | 4.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD | 63.01 | 99.86 | +1.56% | 0.88x | STRONG 80/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD ⭐ | 36.55 | 98.36 | +1.08% | 1.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | TAO/USD ⭐ | 153.8363 | 96.75 | +1.61% | 7.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | CC/USD | 0.07297 | 81.89 | +0.90% | 1.13x | STRONG 76/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 93.08 | 100.00 | +1.39% | 4.48x | 5371 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.133026 | 100.00 | +1.53% | 11.16x | 8523 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1518.73 | 100.00 | +2.00% | 3.89x | 48803 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 64.18 | 100.00 | +0.85% | 1.26x | 15711 | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 50550.7 | 100.00 | +1.50% | 4.31x | 151966 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0507202 | 100.00 | +1.86% | 5.45x | 8424 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.82816 | 100.00 | +2.10% | 3.52x | 29661 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | LINK/USD ⭐ | 7.65431 | 97.53 | +2.24% | 1.73x | 7255 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | LTC/USD ⭐ | 36.55 | 95.11 | +1.08% | 1.71x | 13751 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD ⭐ | 153.7437 | 90.80 | +1.61% | 7.37x | 6515 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | BNB/USD | 465.17 | 90.02 | +1.50% | 1.82x | 3735 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 12 | AVAX/USD | 5.918 | 89.44 | +1.59% | 2.33x | 2793 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, XBT/USD, XRP/USD, XDG/USD, LINK/USD, HYPE/USD, ADA/USD, AAVE/USD, LTC/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
