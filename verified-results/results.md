# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T05:46:42.748697+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46585172772
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7e31e7ce56dad5fb992c646514e9c1839a08f342 (atomic ledger/results publication)
**Ledger generation:** 2546 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.36 | 104.029 | 97.914 | +8.14% | +0.46% | 1.38x | 4.2 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2797 | 96.204 | 85.505 | +4.53% | +0.52% | 1.81x | 2.4 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.46 | 84.842 | 68.905 | +2.19% | +0.19% | 7.64x | 2.9 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 60525.2 | 82.406 | 66.598 | +1.66% | +0.16% | 4.04x | 0.0 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.789e-06 | 82.376 | 78.576 | +5.25% | +0.08% | 1.34x | 5.3 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002933 | 79.418 | 77.215 | +4.64% | +0.31% | 1.07x | 10.2 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.09239 | 72.532 | 72.040 | +10.67% | +0.69% | 0.71x | 20.6 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XRP/USD | 0.95246 | 72.350 | 62.541 | +1.12% | +0.12% | 1.92x | 0.6 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0596224 | 71.864 | 58.670 | +0.57% | -0.36% | 3.99x | 0.6 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.05245 | 69.714 | 55.572 | +1.14% | -0.17% | 5.70x | 1.9 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1700.17 | 68.879 | 70.410 | +2.21% | +0.16% | 0.77x | 0.1 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.125301 | 66.731 | 61.070 | +0.96% | +0.14% | 1.50x | 1.1 | 2026-12-01T05:46:35.157536+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.914 | 26.36 | +0.46% | 1.38x |
| 2 | NEAR/USD | 85.505 | 3.2797 | +0.52% | 1.81x |
| 3 | PEPE/USD | 78.576 | 3.789e-06 | +0.08% | 1.34x |
| 4 | PUMP/USD | 77.215 | 0.002933 | +0.31% | 1.07x |
| 5 | USELESS/USD | 72.040 | 0.09239 | +0.69% | 0.71x |
| 6 | ETH/USD | 70.410 | 1700.17 | +0.16% | 0.77x |
| 7 | HYPE/USD | 68.905 | 69.46 | +0.19% | 7.64x |
| 8 | XBT/USD | 66.598 | 60525.2 | +0.16% | 4.04x |
| 9 | XRP/USD | 62.541 | 0.95246 | +0.12% | 1.92x |
| 10 | XLM/USD | 61.070 | 0.125301 | +0.14% | 1.50x |
| 11 | XDG/USD | 58.670 | 0.0596224 | -0.36% | 3.99x |
| 12 | NIGHT/USD | 55.572 | 0.05245 | -0.17% | 5.70x |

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

- Persisted scans: 2546; predictions: 22748; observations: 1543005.
- Matured sampled outcomes across 1/6/24/48h: 59960; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46585172772 · **Generation:** 2546 · **Legacy run:** 46585172772
**Main quote time:** 2026-12-01T05:46:42.748697+00:00 · **Legacy report time:** 2026-12-01T05:47:28.156823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.36 | 104.03 | +0.46% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.2797 | 96.20 | +0.52% | 1.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.46 | 84.84 | +0.19% | 7.64x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 60525.2 | 82.41 | +0.16% | 4.04x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.789e-06 | 82.38 | +0.08% | 1.34x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.002933 | 79.42 | +0.31% | 1.07x | STRONG 80/100 | HIGH 68/100 | Watch |
| 7 | USELESS/USD | 0.09239 | 72.53 | +0.69% | 0.71x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 8 | XRP/USD | 0.95246 | 72.35 | +0.12% | 1.92x | STRONG 71/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0596224 | 71.86 | -0.36% | 3.99x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | NIGHT/USD | 0.05245 | 69.71 | -0.17% | 5.70x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1700.17 | 68.88 | +0.16% | 0.77x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.125301 | 66.73 | +0.14% | 1.50x | MODERATE 68/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2714 | 98.08 | +0.52% | 1.81x | 16174 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 26.36 | 93.05 | +0.46% | 1.38x | 10497 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.787e-06 | 90.00 | +0.08% | 1.34x | 6648 | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002934 | 83.10 | +0.31% | 1.07x | 6130 | STRONG 82/100 | HIGH 68/100 | Watch |
| 5 | QNT/USD | 145.17 | 80.59 | +0.62% | 1.26x | 6264 | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 60503.2 | 79.91 | +0.16% | 4.04x | 171939 | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD ⭐ | 69.37 | 79.51 | +0.19% | 7.64x | 20630 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, HYPE/USD, XBT/USD, PEPE/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
