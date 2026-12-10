# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:29:30.174102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48555932279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b6a71bab3676380725c2ef271da520f37d7df5df (atomic ledger/results publication)
**Ledger generation:** 3682 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.918 | 107.748 | 94.976 | +8.30% | +0.42% | 2.07x | 10.0 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.09844 | 88.144 | 66.927 | +5.70% | +2.63% | 1.81x | 33.2 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 94.82 | 69.659 | 63.509 | +2.33% | +0.17% | 1.53x | 8.5 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07925 | 68.173 | 43.766 | +3.06% | +1.88% | 2.98x | 29.3 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 5 | FET/USD | 0.0923 | 64.329 | 76.709 | +6.21% | -1.71% | 0.62x | 21.7 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | WEAK 27/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | TAO/USD | 151.235 | 60.522 | 55.308 | +0.74% | +0.23% | 1.41x | 9.7 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.77729 | 57.936 | 50.831 | +1.67% | +1.36% | 1.03x | 10.4 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5429 | 57.138 | 47.957 | +0.82% | -0.53% | 2.19x | 5.5 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2511 | 49.193 | 33.994 | +1.25% | +0.04% | 3.77x | 11.9 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02444 | 41.854 | 39.810 | +2.13% | +0.37% | 1.02x | 16.4 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.04166 | 32.143 | 37.413 | +2.48% | +0.10% | 0.42x | 21.6 | 2026-12-10T13:29:22.271322+00:00 | Not calibrated | WEAK 26/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.976 | 26.918 | +0.42% | 2.07x |
| 2 | FET/USD | 76.709 | 0.0923 | -1.71% | 0.62x |
| 3 | CAP/USD | 66.927 | 0.09844 | +2.63% | 1.81x |
| 4 | AAVE/USD | 63.509 | 94.82 | +0.17% | 1.53x |
| 5 | TAO/USD | 55.308 | 151.235 | +0.23% | 1.41x |
| 6 | DGAI/USD | 50.831 | 0.77729 | +1.36% | 1.03x |
| 7 | DOT/USD | 47.957 | 0.5429 | -0.53% | 2.19x |
| 8 | TRUST/USD | 43.766 | 0.07925 | +1.88% | 2.98x |
| 9 | XDC/USD | 39.810 | 0.02444 | +0.37% | 1.02x |
| 10 | ZAMA/USD | 37.413 | 0.04166 | +0.10% | 0.42x |
| 11 | TIA/USD | 33.994 | 0.2511 | +0.04% | 3.77x |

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

- Persisted scans: 3682; predictions: 34570; observations: 2230144.
- Matured sampled outcomes across 1/6/24/48h: 97522; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48555932279 · **Generation:** 3682 · **Legacy run:** 48555932279
**Main quote time:** 2026-12-10T13:29:30.174102+00:00 · **Legacy report time:** 2026-12-10T13:30:07.124083+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.918 | 107.75 | +0.42% | 2.07x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD | 0.09844 | 88.14 | +2.63% | 1.81x | STRONG 79/100 | HIGH 67/100 | Consider small entry |
| 3 | AAVE/USD | 94.82 | 69.66 | +0.17% | 1.53x | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | TRUST/USD | 0.07925 | 68.17 | +1.88% | 2.98x | STRONG 79/100 | HIGH 67/100 | Watch |
| 5 | FET/USD | 0.0923 | 64.33 | -1.71% | 0.62x | WEAK 27/100 | EXTREME 92/100 | Do nothing |
| 6 | TAO/USD ⭐ | 151.235 | 60.52 | +0.23% | 1.41x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.77729 | 57.94 | +1.36% | 1.03x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 8 | DOT/USD ⭐ | 0.5429 | 57.14 | -0.53% | 2.19x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 9 | TIA/USD | 0.2511 | 49.19 | +0.04% | 3.77x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 10 | XDC/USD ⭐ | 0.02444 | 41.85 | +0.37% | 1.02x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 11 | ZAMA/USD | 0.04166 | 32.14 | +0.10% | 0.42x | WEAK 26/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.953 | 92.09 | +0.92% | 2.08x | 12755 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.77779 | 56.06 | +1.48% | 1.05x | 38868 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 3 | TAO/USD ⭐ | 151.4897 | 50.83 | +0.67% | 1.23x | 8905 | MODERATE 65/100 | HIGH 68/100 | Watch |
| 4 | XDC/USD ⭐ | 0.02444 | 50.32 | +0.20% | 1.07x | 4186 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 5 | DOT/USD ⭐ | 0.5425 | 47.79 | +0.37% | 1.71x | 9548 | STRONG 79/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, TAO/USD, DGAI/USD, DOT/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
