# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T08:06:52.420694+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46603686844
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** be062d0c390d32e1a039c501734e6344530b1182 (atomic ledger/results publication)
**Ledger generation:** 2560 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2721 | 97.509 | 83.500 | +4.29% | -0.20% | 5.79x | 3.1 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002927 | 94.985 | 80.326 | +4.42% | -0.07% | 12.39x | 6.8 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1448 | 88.253 | 79.181 | +8.95% | +1.12% | 1.35x | 41.6 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | SKY/USD | 0.05224 | 81.885 | 67.171 | +4.84% | -0.06% | 17.26x | 7.7 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ADA/USD | 0.150386 | 81.088 | 65.015 | +2.18% | +0.21% | 2.69x | 3.9 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.95355 | 78.314 | 63.194 | +1.24% | +0.02% | 4.15x | 0.9 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.85 | 77.467 | 63.337 | +1.29% | -0.17% | 2.75x | 1.5 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1701.05 | 72.481 | 70.780 | +2.26% | +0.26% | 1.04x | 0.1 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 60624.4 | 69.255 | 67.765 | +1.82% | +0.14% | 1.08x | 0.0 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 73.08 | 68.680 | 60.013 | +0.81% | +0.16% | 1.78x | 1.4 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 11 | DOT/USD | 0.6716 | 62.715 | 47.119 | +1.77% | +0.12% | 2.52x | 1.5 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SYRUP/USD | 0.07557 | 62.615 | 68.729 | +7.90% | -0.98% | 0.88x | 17.2 | 2026-12-01T08:06:44.867506+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 83.500 | 3.2721 | -0.20% | 5.79x |
| 2 | PUMP/USD | 80.326 | 0.002927 | -0.07% | 12.39x |
| 3 | XTEN/USD | 79.181 | 0.1448 | +1.12% | 1.35x |
| 4 | ETH/USD | 70.780 | 1701.05 | +0.26% | 1.04x |
| 5 | SYRUP/USD | 68.729 | 0.07557 | -0.98% | 0.88x |
| 6 | XBT/USD | 67.765 | 60624.4 | +0.14% | 1.08x |
| 7 | SKY/USD | 67.171 | 0.05224 | -0.06% | 17.26x |
| 8 | ADA/USD | 65.015 | 0.150386 | +0.21% | 2.69x |
| 9 | HYPE/USD | 63.337 | 68.85 | -0.17% | 2.75x |
| 10 | XRP/USD | 63.194 | 0.95355 | +0.02% | 4.15x |
| 11 | SOL/USD | 60.013 | 73.08 | +0.16% | 1.78x |
| 12 | DOT/USD | 47.119 | 0.6716 | +0.12% | 2.52x |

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

- Persisted scans: 2560; predictions: 22916; observations: 1551544.
- Matured sampled outcomes across 1/6/24/48h: 60472; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46603686844 · **Generation:** 2560 · **Legacy run:** 46603686844
**Main quote time:** 2026-12-01T08:06:52.420694+00:00 · **Legacy report time:** 2026-12-01T08:07:43.332082+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2721 | 97.51 | -0.20% | 5.79x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.002927 | 94.98 | -0.07% | 12.39x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | XTEN/USD ⭐ | 0.1448 | 88.25 | +1.12% | 1.35x | STRONG 84/100 | VERY_HIGH 77/100 | Watch |
| 4 | SKY/USD | 0.05224 | 81.88 | -0.06% | 17.26x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | ADA/USD ⭐ | 0.150386 | 81.09 | +0.21% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.95355 | 78.31 | +0.02% | 4.15x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 68.85 | 77.47 | -0.17% | 2.75x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD ⭐ | 1701.05 | 72.48 | +0.26% | 1.04x | STRONG 81/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD ⭐ | 60624.4 | 69.25 | +0.14% | 1.08x | STRONG 70/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 73.08 | 68.68 | +0.16% | 1.78x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 11 | DOT/USD | 0.6716 | 62.71 | +0.12% | 2.52x | STRONG 76/100 | HIGH 60/100 | Watch |
| 12 | SYRUP/USD | 0.07557 | 62.61 | -0.98% | 0.88x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1448 | 89.75 | +1.12% | 1.35x | 14859 | STRONG 85/100 | VERY_HIGH 77/100 | Watch |
| 2 | ETH/USD ⭐ | 1699.69 | 78.95 | +0.26% | 1.04x | 48968 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD | 0.7774 | 76.91 | +0.58% | 1.23x | 5960 | MODERATE 68/100 | HIGH 68/100 | Watch |
| 4 | QNT/USD | 144.41 | 74.89 | +0.35% | 2.12x | 5916 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.150386 | 74.37 | +0.21% | 2.69x | 8109 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 60561.1 | 73.32 | +0.14% | 1.08x | 171053 | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.1068 | 72.49 | +0.09% | 2.48x | 3944 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XTEN/USD, ADA/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
