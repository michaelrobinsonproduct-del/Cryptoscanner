# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:53:10.390913+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46865068684
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0482fd96749144a280049b5d0a6b36bec64393f9 (atomic ledger/results publication)
**Ledger generation:** 2718 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00937 | 79.192 | 82.261 | +8.70% | +0.54% | 0.42x | 10.7 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | QNT/USD | 148.01 | 61.660 | 58.821 | +3.21% | -0.27% | 1.42x | 4.7 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XAUT/USD | 3621.7 | 53.618 | 39.045 | +0.90% | -0.09% | 10.52x | 0.3 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025888 | 50.830 | 34.731 | +0.95% | +0.22% | 2.65x | 5.8 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TON/USD | 0.976 | 47.318 | 33.341 | +0.62% | -0.20% | 11.59x | 10.3 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TRX/USD | 0.293546 | 45.199 | 51.499 | +1.83% | +0.14% | 0.30x | 1.1 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PONS/USD | 0.118 | 36.651 | 40.478 | +1.99% | +0.25% | 0.49x | 8.5 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | CT/USD | 0.1386 | 27.980 | 38.022 | +3.05% | -0.22% | 0.10x | 28.9 | 2026-12-02T10:53:01.728156+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.261 | 0.00937 | +0.54% | 0.42x |
| 2 | QNT/USD | 58.821 | 148.01 | -0.27% | 1.42x |
| 3 | TRX/USD | 51.499 | 0.293546 | +0.14% | 0.30x |
| 4 | PONS/USD | 40.478 | 0.118 | +0.25% | 0.49x |
| 5 | XAUT/USD | 39.045 | 3621.7 | -0.09% | 10.52x |
| 6 | CT/USD | 38.022 | 0.1386 | -0.22% | 0.10x |
| 7 | SENT/USD | 34.731 | 0.025888 | +0.22% | 2.65x |
| 8 | TON/USD | 33.341 | 0.976 | -0.20% | 11.59x |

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

- Persisted scans: 2718; predictions: 24686; observations: 1648034.
- Matured sampled outcomes across 1/6/24/48h: 67439; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 303 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46865068684 · **Generation:** 2718 · **Legacy run:** 46865068684
**Main quote time:** 2026-12-02T10:53:10.390913+00:00 · **Legacy report time:** 2026-12-02T10:54:11.457936+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00937 | 79.19 | +0.54% | 0.42x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | QNT/USD | 148.01 | 61.66 | -0.27% | 1.42x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | XAUT/USD | 3621.7 | 53.62 | -0.09% | 10.52x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 4 | SENT/USD | 0.025888 | 50.83 | +0.22% | 2.65x | STRONG 80/100 | HIGH 67/100 | Watch |
| 5 | TON/USD | 0.976 | 47.32 | -0.20% | 11.59x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 6 | TRX/USD | 0.293546 | 45.20 | +0.14% | 0.30x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 7 | PONS/USD | 0.118 | 36.65 | +0.25% | 0.49x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |
| 8 | CT/USD | 0.1386 | 27.98 | -0.22% | 0.10x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
