# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T05:02:36.729178+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47753038280
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2775f0dab79f0bc81c2d01759b83c4f216d65d3c (atomic ledger/results publication)
**Ledger generation:** 3344 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1478.26 | 95.947 | 78.236 | +3.32% | +0.54% | 3.07x | 0.1 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47363 | 86.172 | 69.736 | +2.11% | +0.29% | 2.56x | 0.0 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LINK/USD | 7.65222 | 80.485 | 62.854 | +1.42% | +0.53% | 6.86x | 4.2 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5935 | 78.406 | 61.550 | +1.18% | +0.37% | 3.32x | 3.4 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 121.21 | 76.936 | 58.878 | +0.99% | +0.61% | 4.79x | 0.8 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PEPE/USD | 3.554e-06 | 74.877 | 61.162 | +1.28% | +0.74% | 2.00x | 5.6 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.0496251 | 73.992 | 63.572 | +1.28% | +0.31% | 1.89x | 0.8 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HBAR/USD | 0.05016 | 72.878 | 55.285 | +0.56% | +0.52% | 4.26x | 4.0 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 62.74 | 68.752 | 57.107 | +0.53% | +1.44% | 1.45x | 3.2 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 35.46 | 67.374 | 67.922 | +2.25% | +0.65% | 0.62x | 5.6 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77949 | 67.277 | 64.300 | +1.34% | +0.16% | 1.22x | 0.1 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 61.67 | 66.289 | 59.331 | +0.85% | +0.60% | 1.39x | 3.2 | 2026-12-07T05:02:30.076991+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 78.236 | 1478.26 | +0.54% | 3.07x |
| 2 | XBT/USD | 69.736 | 47363 | +0.29% | 2.56x |
| 3 | LTC/USD | 67.922 | 35.46 | +0.65% | 0.62x |
| 4 | XRP/USD | 64.300 | 0.77949 | +0.16% | 1.22x |
| 5 | XDG/USD | 63.572 | 0.0496251 | +0.31% | 1.89x |
| 6 | LINK/USD | 62.854 | 7.65222 | +0.53% | 6.86x |
| 7 | SUI/USD | 61.550 | 0.5935 | +0.37% | 3.32x |
| 8 | PEPE/USD | 61.162 | 3.554e-06 | +0.74% | 2.00x |
| 9 | SOL/USD | 59.331 | 61.67 | +0.60% | 1.39x |
| 10 | QNT/USD | 58.878 | 121.21 | +0.61% | 4.79x |
| 11 | HYPE/USD | 57.107 | 62.74 | +1.44% | 1.45x |
| 12 | HBAR/USD | 55.285 | 0.05016 | +0.52% | 4.26x |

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

- Persisted scans: 3344; predictions: 31052; observations: 2028216.
- Matured sampled outcomes across 1/6/24/48h: 87750; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47753038280 · **Generation:** 3344 · **Legacy run:** 47753038280
**Main quote time:** 2026-12-07T05:02:36.729178+00:00 · **Legacy report time:** 2026-12-07T05:03:10.915607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1478.26 | 95.95 | +0.54% | 3.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47363 | 86.17 | +0.29% | 2.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD | 7.65222 | 80.48 | +0.53% | 6.86x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5935 | 78.41 | +0.37% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 121.21 | 76.94 | +0.61% | 4.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.554e-06 | 74.88 | +0.74% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD ⭐ | 0.0496251 | 73.99 | +0.31% | 1.89x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | HBAR/USD | 0.05016 | 72.88 | +0.52% | 4.26x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD | 62.74 | 68.75 | +1.44% | 1.45x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 35.46 | 67.37 | +0.65% | 0.62x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD ⭐ | 0.77949 | 67.28 | +0.16% | 1.22x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD ⭐ | 61.67 | 66.29 | +0.60% | 1.39x | STRONG 88/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1479.28 | 100.00 | +0.54% | 3.07x | 54896 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47394 | 85.16 | +0.29% | 2.56x | 189534 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0496526 | 71.43 | +0.31% | 1.89x | 15118 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.04623 | 70.32 | +0.80% | 7.62x | 22611 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 3.556e-06 | 68.67 | +0.74% | 2.00x | 10681 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.78011 | 68.57 | +0.16% | 1.22x | 44710 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5935 | 68.49 | +0.37% | 3.32x | 11030 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | QNT/USD ⭐ | 121.21 | 67.20 | +0.61% | 4.79x | 10536 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | AKE/USD | 0.00049369 | 64.42 | +1.93% | 1.42x | 7059 | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 10 | SOL/USD ⭐ | 61.71 | 63.13 | +0.60% | 1.39x | 51920 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, SUI/USD, QNT/USD, PEPE/USD, XDG/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
