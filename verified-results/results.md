# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T12:37:39.582200+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46647492346
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6d24c4bcbbc4da67ca8242d9ff4a1b5f61f0d568 (atomic ledger/results publication)
**Ledger generation:** 2587 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1097 | 91.879 | 85.250 | +5.68% | +0.55% | 1.39x | 9.1 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002971 | 89.100 | 91.744 | +5.99% | +0.17% | 0.65x | 6.7 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2763 | 88.481 | 84.896 | +4.42% | -0.09% | 1.41x | 2.1 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.4 | 77.558 | 79.316 | +3.58% | -0.37% | 1.01x | 1.4 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7933 | 77.227 | 81.416 | +6.38% | +0.14% | 0.51x | 3.8 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1711.91 | 75.526 | 75.350 | +2.91% | -0.07% | 1.05x | 0.1 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 61121.7 | 75.345 | 73.612 | +2.66% | -0.16% | 1.26x | 0.0 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 73.8 | 74.605 | 66.972 | +1.81% | -0.05% | 1.79x | 1.4 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 9.26652 | 73.173 | 59.231 | +0.72% | -0.21% | 6.69x | 1.7 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VVV/USD | 25.566 | 72.529 | 85.098 | +4.89% | -0.72% | 0.10x | 8.2 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ADA/USD | 0.151085 | 72.402 | 69.300 | +2.66% | -0.23% | 1.42x | 4.2 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 12 | STX/USD | 0.2797 | 68.811 | 72.764 | +6.39% | +0.47% | 0.37x | 7.2 | 2026-12-01T12:37:31.520687+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 91.744 | 0.002971 | +0.17% | 0.65x |
| 2 | ENA/USD | 85.250 | 0.1097 | +0.55% | 1.39x |
| 3 | VVV/USD | 85.098 | 25.566 | -0.72% | 0.10x |
| 4 | NEAR/USD | 84.896 | 3.2763 | -0.09% | 1.41x |
| 5 | TRUMP/USD | 81.416 | 0.7933 | +0.14% | 0.51x |
| 6 | HYPE/USD | 79.316 | 70.4 | -0.37% | 1.01x |
| 7 | ETH/USD | 75.350 | 1711.91 | -0.07% | 1.05x |
| 8 | XBT/USD | 73.612 | 61121.7 | -0.16% | 1.26x |
| 9 | STX/USD | 72.764 | 0.2797 | +0.47% | 0.37x |
| 10 | ADA/USD | 69.300 | 0.151085 | -0.23% | 1.42x |
| 11 | SOL/USD | 66.972 | 73.8 | -0.05% | 1.79x |
| 12 | LINK/USD | 59.231 | 9.26652 | -0.21% | 6.69x |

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

- Persisted scans: 2587; predictions: 23240; observations: 1568014.
- Matured sampled outcomes across 1/6/24/48h: 61527; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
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

**Writer:** 46647492346 · **Generation:** 2587 · **Legacy run:** 46647492346
**Main quote time:** 2026-12-01T12:37:39.582200+00:00 · **Legacy report time:** 2026-12-01T12:38:35.700182+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1097 | 91.88 | +0.55% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.002971 | 89.10 | +0.17% | 0.65x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 3.2763 | 88.48 | -0.09% | 1.41x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 70.4 | 77.56 | -0.37% | 1.01x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD | 0.7933 | 77.23 | +0.14% | 0.51x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1711.91 | 75.53 | -0.07% | 1.05x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 61121.7 | 75.34 | -0.16% | 1.26x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 73.8 | 74.61 | -0.05% | 1.79x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 9.26652 | 73.17 | -0.21% | 6.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | VVV/USD | 25.566 | 72.53 | -0.72% | 0.10x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | ADA/USD | 0.151085 | 72.40 | -0.23% | 1.42x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 12 | STX/USD | 0.2797 | 68.81 | +0.47% | 0.37x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1097 | 85.21 | +0.55% | 1.39x | 4598 | STRONG 93/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
