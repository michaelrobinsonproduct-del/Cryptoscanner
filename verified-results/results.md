# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:58:17.537123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46896578436
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5d796f81e32df7aa7f74854eafcf3a51343cbbe0 (atomic ledger/results publication)
**Ledger generation:** 2736 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 8.979 | 73.092 | 57.360 | +0.82% | +0.15% | 6.05x | 2.7 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SENT/USD | 0.026978 | 71.524 | 64.371 | +5.20% | -0.31% | 1.87x | 6.7 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | BILL/USD | 0.004428 | 68.199 | 54.270 | +3.85% | +0.45% | 2.17x | 6.8 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.07814 | 65.221 | 60.382 | +4.17% | +0.31% | 1.33x | 9.0 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 5 | QNT/USD | 149.78 | 64.067 | 67.146 | +4.45% | -0.15% | 0.77x | 5.3 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XAUT/USD | 3653.6 | 60.197 | 45.758 | +1.79% | -0.11% | 2.59x | 0.3 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 7 | RARE/USD | 0.01125 | 57.706 | 63.270 | +8.38% | -0.09% | 0.49x | 26.7 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0594147 | 56.229 | 59.014 | +1.25% | +0.37% | 0.54x | 0.2 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6747 | 55.882 | 59.600 | +1.11% | +0.19% | 0.53x | 1.5 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1678.77 | 55.259 | 62.182 | +1.03% | +0.07% | 0.27x | 0.1 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 6.526 | 53.852 | 38.698 | +0.26% | +0.03% | 2.70x | 4.6 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 59800.2 | 52.026 | 56.916 | +0.27% | -0.06% | 0.54x | 0.0 | 2026-12-02T13:58:11.265935+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 67.146 | 149.78 | -0.15% | 0.77x |
| 2 | SENT/USD | 64.371 | 0.026978 | -0.31% | 1.87x |
| 3 | RARE/USD | 63.270 | 0.01125 | -0.09% | 0.49x |
| 4 | ETH/USD | 62.182 | 1678.77 | +0.07% | 0.27x |
| 5 | CC/USD | 60.382 | 0.07814 | +0.31% | 1.33x |
| 6 | SUI/USD | 59.600 | 0.6747 | +0.19% | 0.53x |
| 7 | XDG/USD | 59.014 | 0.0594147 | +0.37% | 0.54x |
| 8 | LINK/USD | 57.360 | 8.979 | +0.15% | 6.05x |
| 9 | XBT/USD | 56.916 | 59800.2 | -0.06% | 0.54x |
| 10 | BILL/USD | 54.270 | 0.004428 | +0.45% | 2.17x |
| 11 | XAUT/USD | 45.758 | 3653.6 | -0.11% | 2.59x |
| 12 | AVAX/USD | 38.698 | 6.526 | +0.03% | 2.70x |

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

- Persisted scans: 2736; predictions: 24898; observations: 1659032.
- Matured sampled outcomes across 1/6/24/48h: 68268; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 317 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46896578436 · **Generation:** 2736 · **Legacy run:** 46896578436
**Main quote time:** 2026-12-02T13:58:17.537123+00:00 · **Legacy report time:** 2026-12-02T13:59:09.034906+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 8.979 | 73.09 | +0.15% | 6.05x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD | 0.026978 | 71.52 | -0.31% | 1.87x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 3 | BILL/USD ⭐ | 0.004428 | 68.20 | +0.45% | 2.17x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07814 | 65.22 | +0.31% | 1.33x | STRONG 88/100 | HIGH 60/100 | Watch |
| 5 | QNT/USD | 149.78 | 64.07 | -0.15% | 0.77x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | XAUT/USD | 3653.6 | 60.20 | -0.11% | 2.59x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 7 | RARE/USD | 0.01125 | 57.71 | -0.09% | 0.49x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 8 | XDG/USD | 0.0594147 | 56.23 | +0.37% | 0.54x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.6747 | 55.88 | +0.19% | 0.53x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1678.77 | 55.26 | +0.07% | 0.27x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 6.526 | 53.85 | +0.03% | 2.70x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 59800.2 | 52.03 | -0.06% | 0.54x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07814 | 75.63 | +0.31% | 1.33x | 5361 | STRONG 93/100 | HIGH 60/100 | Watch |
| 2 | BILL/USD ⭐ | 0.004432 | 71.60 | +0.45% | 2.17x | 1968 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** BILL/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
