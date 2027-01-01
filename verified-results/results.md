# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T03:02:29.710793+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53078222937
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6870daa803373b4509bf8f239f126f6d1de91d4 (atomic ledger/results publication)
**Ledger generation:** 6111 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.5 | 64.865 | 58.783 | +0.74% | +0.48% | 1.37x | 2.8 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 399 | 61.027 | 51.934 | +0.86% | +0.19% | 1.82x | 2.0 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XLM/USD | 0.106583 | 60.433 | 55.510 | +0.34% | +0.05% | 1.47x | 3.8 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 34.875 | 59.080 | 53.603 | +0.39% | +0.19% | 1.45x | 8.3 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07794 | 58.406 | 57.772 | +1.04% | +1.70% | 0.22x | 9.0 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 40.1 | 58.219 | 53.913 | +0.33% | +0.03% | 1.42x | 2.5 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 60.13 | 56.372 | 58.856 | +0.67% | +0.18% | 0.66x | 1.7 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.13848 | 56.189 | 54.569 | +3.08% | -0.01% | 1.17x | 9.4 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74204 | 53.558 | 57.627 | +0.44% | +0.06% | 0.56x | 0.9 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 153.7037 | 48.846 | 52.566 | +0.79% | -0.10% | 0.68x | 15.9 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | TON/USD | 0.693 | 45.364 | 29.641 | +0.29% | +0.14% | 13.85x | 14.5 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XDG/USD | 0.046231 | 42.460 | 47.578 | +0.36% | -0.01% | 0.49x | 0.2 | 2027-01-01T03:02:23.488167+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 58.856 | 60.13 | +0.18% | 0.66x |
| 2 | HYPE/USD | 58.783 | 70.5 | +0.48% | 1.37x |
| 3 | STRK/USD | 57.772 | 0.07794 | +1.70% | 0.22x |
| 4 | XRP/USD | 57.627 | 0.74204 | +0.06% | 0.56x |
| 5 | XLM/USD | 55.510 | 0.106583 | +0.05% | 1.47x |
| 6 | ONDO/USD | 54.569 | 0.13848 | -0.01% | 1.17x |
| 7 | LTC/USD | 53.913 | 40.1 | +0.03% | 1.42x |
| 8 | VVV/USD | 53.603 | 34.875 | +0.19% | 1.45x |
| 9 | TAO/USD | 52.566 | 153.7037 | -0.10% | 0.68x |
| 10 | XMR/USD | 51.934 | 399 | +0.19% | 1.82x |
| 11 | XDG/USD | 47.578 | 0.046231 | -0.01% | 0.49x |
| 12 | TON/USD | 29.641 | 0.693 | +0.14% | 13.85x |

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

- Persisted scans: 6111; predictions: 59237; observations: 3690709.
- Matured sampled outcomes across 1/6/24/48h: 183450; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1358 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53078222937 · **Generation:** 6111 · **Legacy run:** 53078222937
**Main quote time:** 2027-01-01T03:02:29.710793+00:00 · **Legacy report time:** 2027-01-01T03:03:06.473772+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.5 | 64.86 | +0.48% | 1.37x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 399 | 61.03 | +0.19% | 1.82x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD | 0.106583 | 60.43 | +0.05% | 1.47x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 34.875 | 59.08 | +0.19% | 1.45x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD | 0.07794 | 58.41 | +1.70% | 0.22x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 40.1 | 58.22 | +0.03% | 1.42x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 60.13 | 56.37 | +0.18% | 0.66x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | ONDO/USD | 0.13848 | 56.19 | -0.01% | 1.17x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.74204 | 53.56 | +0.06% | 0.56x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 153.7037 | 48.85 | -0.10% | 0.68x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | TON/USD | 0.693 | 45.36 | +0.14% | 13.85x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.046231 | 42.46 | -0.01% | 0.49x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.51 | 61.17 | +0.48% | 1.37x | 16295 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 399.19 | 52.80 | +0.19% | 1.82x | 6144 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
