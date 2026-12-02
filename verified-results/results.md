# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:05:12.177296+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46930442309
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** de3e4056864a3ec22da048081130f21a284dc853 (atomic ledger/results publication)
**Ledger generation:** 2754 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00893 | 73.448 | 63.647 | +3.60% | +0.79% | 1.59x | 11.2 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1666.29 | 69.227 | 56.625 | +0.28% | -0.48% | 3.07x | 0.7 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BILL/USD | 0.004737 | 68.461 | 69.920 | +11.09% | +0.19% | 0.76x | 12.7 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6698 | 65.153 | 51.790 | +0.37% | -0.33% | 8.52x | 1.5 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.026854 | 63.916 | 63.895 | +4.71% | -0.78% | 1.39x | 1.1 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TAO/USD | 182.9239 | 62.817 | 50.558 | +0.71% | -0.55% | 3.07x | 7.5 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07765 | 56.942 | 56.238 | +3.52% | -0.21% | 1.17x | 7.7 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0589074 | 56.666 | 50.301 | +0.39% | -0.21% | 1.74x | 1.5 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 9 | QNT/USD | 147.87 | 55.742 | 58.722 | +3.12% | -0.35% | 0.88x | 4.7 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LINK/USD | 8.93534 | 47.857 | 48.746 | +0.33% | -0.23% | 1.03x | 3.4 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.2911 | 45.275 | 46.033 | +0.98% | -0.03% | 0.94x | 0.0 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | CRV/USD | 0.17383 | 43.433 | 31.321 | +0.53% | -0.58% | 12.92x | 10.4 | 2026-12-02T17:05:03.534893+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BILL/USD | 69.920 | 0.004737 | +0.19% | 0.76x |
| 2 | SENT/USD | 63.895 | 0.026854 | -0.78% | 1.39x |
| 3 | MON/USD | 63.647 | 0.00893 | +0.79% | 1.59x |
| 4 | QNT/USD | 58.722 | 147.87 | -0.35% | 0.88x |
| 5 | ETH/USD | 56.625 | 1666.29 | -0.48% | 3.07x |
| 6 | CC/USD | 56.238 | 0.07765 | -0.21% | 1.17x |
| 7 | SUI/USD | 51.790 | 0.6698 | -0.33% | 8.52x |
| 8 | TAO/USD | 50.558 | 182.9239 | -0.55% | 3.07x |
| 9 | XDG/USD | 50.301 | 0.0589074 | -0.21% | 1.74x |
| 10 | LINK/USD | 48.746 | 8.93534 | -0.23% | 1.03x |
| 11 | TRX/USD | 46.033 | 0.2911 | -0.03% | 0.94x |
| 12 | CRV/USD | 31.321 | 0.17383 | -0.58% | 12.92x |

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

- Persisted scans: 2754; predictions: 25114; observations: 1670029.
- Matured sampled outcomes across 1/6/24/48h: 69083; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46930442309 · **Generation:** 2754 · **Legacy run:** 46930442309
**Main quote time:** 2026-12-02T17:05:12.177296+00:00 · **Legacy report time:** 2026-12-02T17:06:26.662595+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00893 | 73.45 | +0.79% | 1.59x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD | 1666.29 | 69.23 | -0.48% | 3.07x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | BILL/USD | 0.004737 | 68.46 | +0.19% | 0.76x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 4 | SUI/USD | 0.6698 | 65.15 | -0.33% | 8.52x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.026854 | 63.92 | -0.78% | 1.39x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 6 | TAO/USD | 182.9239 | 62.82 | -0.55% | 3.07x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07765 | 56.94 | -0.21% | 1.17x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 8 | XDG/USD | 0.0589074 | 56.67 | -0.21% | 1.74x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 9 | QNT/USD | 147.87 | 55.74 | -0.35% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | LINK/USD | 8.93534 | 47.86 | -0.23% | 1.03x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | TRX/USD | 0.2911 | 45.27 | -0.03% | 0.94x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | CRV/USD | 0.17383 | 43.43 | -0.58% | 12.92x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00901 | 83.24 | +0.79% | 1.59x | 14230 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
