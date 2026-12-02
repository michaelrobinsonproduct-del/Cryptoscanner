# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:38:46.320408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46964848978
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4e861795943558300eb3361512de18dec24a3584 (atomic ledger/results publication)
**Ledger generation:** 2774 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3478 | 122.808 | 94.024 | +6.34% | +2.76% | 26.83x | 10.8 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00915 | 79.939 | 76.618 | +6.15% | +1.22% | 0.72x | 21.9 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TAO/USD | 185.5499 | 78.266 | 61.580 | +2.16% | +0.34% | 4.32x | 7.8 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SPACE/USD | 0.006392 | 72.635 | 62.328 | +4.48% | -0.94% | 2.91x | 1.6 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ETH/USD | 1675.43 | 69.450 | 60.775 | +0.83% | -0.02% | 1.88x | 0.1 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.026608 | 63.142 | 57.314 | +3.76% | +0.49% | 1.34x | 1.1 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6751 | 59.097 | 58.255 | +1.17% | +0.49% | 0.84x | 1.5 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 389.37 | 56.571 | 56.265 | +0.31% | +0.35% | 0.86x | 1.8 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 72.67 | 54.363 | 56.825 | +0.36% | +0.03% | 0.74x | 1.4 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.058969 | 50.254 | 48.791 | +0.49% | -0.05% | 1.17x | 1.3 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CC/USD | 0.07668 | 48.861 | 50.490 | +2.23% | +0.43% | 0.62x | 1.3 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6729 | 47.241 | 37.803 | +0.78% | +0.27% | 1.81x | 1.5 | 2026-12-02T20:38:39.576492+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 94.024 | 3.3478 | +2.76% | 26.83x |
| 2 | MON/USD | 76.618 | 0.00915 | +1.22% | 0.72x |
| 3 | SPACE/USD | 62.328 | 0.006392 | -0.94% | 2.91x |
| 4 | TAO/USD | 61.580 | 185.5499 | +0.34% | 4.32x |
| 5 | ETH/USD | 60.775 | 1675.43 | -0.02% | 1.88x |
| 6 | SUI/USD | 58.255 | 0.6751 | +0.49% | 0.84x |
| 7 | SENT/USD | 57.314 | 0.026608 | +0.49% | 1.34x |
| 8 | SOL/USD | 56.825 | 72.67 | +0.03% | 0.74x |
| 9 | XMR/USD | 56.265 | 389.37 | +0.35% | 0.86x |
| 10 | CC/USD | 50.490 | 0.07668 | +0.43% | 0.62x |
| 11 | XDG/USD | 48.791 | 0.058969 | -0.05% | 1.17x |
| 12 | DOT/USD | 37.803 | 0.6729 | +0.27% | 1.81x |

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

- Persisted scans: 2774; predictions: 25354; observations: 1682229.
- Matured sampled outcomes across 1/6/24/48h: 70086; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 343 (sampled only; not a success-rate estimate).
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

**Writer:** 46964848978 · **Generation:** 2774 · **Legacy run:** 46964848978
**Main quote time:** 2026-12-02T20:38:46.320408+00:00 · **Legacy report time:** 2026-12-02T20:40:01.797961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3478 | 122.81 | +2.76% | 26.83x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD | 0.00915 | 79.94 | +1.22% | 0.72x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 3 | TAO/USD ⭐ | 185.5499 | 78.27 | +0.34% | 4.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SPACE/USD | 0.006392 | 72.63 | -0.94% | 2.91x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 5 | ETH/USD | 1675.43 | 69.45 | -0.02% | 1.88x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD ⭐ | 0.026608 | 63.14 | +0.49% | 1.34x | STRONG 87/100 | HIGH 67/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6751 | 59.10 | +0.49% | 0.84x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD | 389.37 | 56.57 | +0.35% | 0.86x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 72.67 | 54.36 | +0.03% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.058969 | 50.25 | -0.05% | 1.17x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | CC/USD | 0.07668 | 48.86 | +0.43% | 0.62x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 12 | DOT/USD | 0.6729 | 47.24 | +0.27% | 1.81x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3614 | 100.00 | +2.76% | 26.83x | 14404 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02581 | 82.63 | +1.36% | 2.61x | 12665 | STRONG 81/100 | HIGH 67/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.026682 | 73.78 | +0.49% | 1.34x | 6790 | STRONG 92/100 | HIGH 67/100 | Watch |
| 4 | QNT/USD | 146.84 | 71.97 | +0.29% | 5.44x | 6620 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6754 | 66.68 | +0.37% | 2.12x | 4342 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 185.6149 | 66.24 | +0.45% | 2.09x | 5255 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, TAO/USD, SENT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
