# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:33:45.366447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46881621664
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8baf8a36349e0fc2cbec182ea88cf5ca7a0c323f (atomic ledger/results publication)
**Ledger generation:** 2728 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.026 | 72.281 | 76.647 | +6.61% | +0.83% | 0.15x | 20.1 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | MON/USD | 0.00915 | 71.304 | 75.340 | +6.15% | -0.76% | 0.97x | 21.9 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | ETH/USD | 1681.61 | 64.698 | 63.379 | +1.20% | -0.14% | 1.20x | 0.1 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 25.305 | 63.555 | 52.274 | +1.53% | +0.29% | 1.98x | 3.2 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 60051.8 | 62.782 | 59.869 | +0.70% | -0.17% | 1.38x | 0.0 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6742 | 60.960 | 59.359 | +1.03% | +0.07% | 1.12x | 1.5 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | QNT/USD | 149.84 | 60.399 | 66.890 | +4.49% | +0.03% | 0.33x | 6.7 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XAUT/USD | 3628.3 | 55.387 | 40.249 | +1.09% | +0.03% | 16.43x | 0.3 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ZEUS/USD | 0.00541 | 54.123 | 63.631 | +7.34% | -1.12% | 0.61x | 37.7 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | WEAK 17/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | LINK/USD | 8.9842 | 53.762 | 58.568 | +0.88% | +0.07% | 0.48x | 2.1 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.293548 | 51.692 | 51.776 | +1.83% | +0.08% | 0.95x | 0.2 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0592072 | 49.676 | 57.748 | +0.90% | -0.01% | 0.20x | 0.2 | 2026-12-02T12:33:38.005743+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 76.647 | 3.026 | +0.83% | 0.15x |
| 2 | MON/USD | 75.340 | 0.00915 | -0.76% | 0.97x |
| 3 | QNT/USD | 66.890 | 149.84 | +0.03% | 0.33x |
| 4 | ZEUS/USD | 63.631 | 0.00541 | -1.12% | 0.61x |
| 5 | ETH/USD | 63.379 | 1681.61 | -0.14% | 1.20x |
| 6 | XBT/USD | 59.869 | 60051.8 | -0.17% | 1.38x |
| 7 | SUI/USD | 59.359 | 0.6742 | +0.07% | 1.12x |
| 8 | LINK/USD | 58.568 | 8.9842 | +0.07% | 0.48x |
| 9 | XDG/USD | 57.748 | 0.0592072 | -0.01% | 0.20x |
| 10 | VVV/USD | 52.274 | 25.305 | +0.29% | 1.98x |
| 11 | TRX/USD | 51.776 | 0.293548 | +0.08% | 0.95x |
| 12 | XAUT/USD | 40.249 | 3628.3 | +0.03% | 16.43x |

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

- Persisted scans: 2728; predictions: 24802; observations: 1654144.
- Matured sampled outcomes across 1/6/24/48h: 67879; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 310 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46881621664 · **Generation:** 2728 · **Legacy run:** 46881621664
**Main quote time:** 2026-12-02T12:33:45.366447+00:00 · **Legacy report time:** 2026-12-02T12:34:50.634136+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.026 | 72.28 | +0.83% | 0.15x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 2 | MON/USD | 0.00915 | 71.30 | -0.76% | 0.97x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | ETH/USD | 1681.61 | 64.70 | -0.14% | 1.20x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 25.305 | 63.55 | +0.29% | 1.98x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 60051.8 | 62.78 | -0.17% | 1.38x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6742 | 60.96 | +0.07% | 1.12x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | QNT/USD | 149.84 | 60.40 | +0.03% | 0.33x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | XAUT/USD | 3628.3 | 55.39 | +0.03% | 16.43x | STRONG 73/100 | HIGH 60/100 | Watch |
| 9 | ZEUS/USD | 0.00541 | 54.12 | -1.12% | 0.61x | WEAK 17/100 | EXTREME 92/100 | Do nothing |
| 10 | LINK/USD | 8.9842 | 53.76 | +0.07% | 0.48x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.293548 | 51.69 | +0.08% | 0.95x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0592072 | 49.68 | -0.01% | 0.20x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6739 | 60.28 | +0.07% | 1.12x | 5068 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
