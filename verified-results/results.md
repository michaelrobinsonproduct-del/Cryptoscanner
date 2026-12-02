# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T04:33:12.378055+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46810227368
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 46f7eb728506ddb70881417f76c7481be61a3659 (atomic ledger/results publication)
**Ledger generation:** 2682 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1671.48 | 71.457 | 59.111 | +0.59% | +0.10% | 2.18x | 0.1 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0591643 | 69.135 | 58.757 | +0.82% | -0.01% | 2.04x | 0.0 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BERA/USD | 0.0845 | 66.288 | 64.881 | +7.10% | +0.12% | 1.08x | 23.7 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | TRX/USD | 0.290776 | 65.617 | 49.167 | +0.87% | +0.29% | 10.76x | 0.0 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 399.79 | 64.701 | 67.814 | +2.99% | +0.58% | 0.40x | 16.3 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 8.96762 | 63.145 | 57.531 | +0.70% | +0.19% | 1.47x | 4.7 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8291 | 62.052 | 56.660 | +0.67% | -0.25% | 1.67x | 6.0 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 60043.9 | 61.702 | 59.776 | +0.68% | +0.15% | 1.12x | 0.0 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 43.18 | 55.385 | 53.831 | +0.84% | -0.05% | 1.18x | 2.3 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 72.62 | 54.911 | 56.342 | +0.29% | +0.01% | 0.85x | 1.4 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEAQ/USD | 0.02449 | 54.658 | 57.837 | +4.75% | +0.57% | 0.39x | 12.2 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.05148 | 53.422 | 37.351 | +0.43% | +0.21% | 3.76x | 1.9 | 2026-12-02T04:33:04.010445+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 67.814 | 399.79 | +0.58% | 0.40x |
| 2 | BERA/USD | 64.881 | 0.0845 | +0.12% | 1.08x |
| 3 | XBT/USD | 59.776 | 60043.9 | +0.15% | 1.12x |
| 4 | ETH/USD | 59.111 | 1671.48 | +0.10% | 2.18x |
| 5 | XDG/USD | 58.757 | 0.0591643 | -0.01% | 2.04x |
| 6 | PEAQ/USD | 57.837 | 0.02449 | +0.57% | 0.39x |
| 7 | LINK/USD | 57.531 | 8.96762 | +0.19% | 1.47x |
| 8 | TRUMP/USD | 56.660 | 0.8291 | -0.25% | 1.67x |
| 9 | SOL/USD | 56.342 | 72.62 | +0.01% | 0.85x |
| 10 | LTC/USD | 53.831 | 43.18 | -0.05% | 1.18x |
| 11 | TRX/USD | 49.167 | 0.290776 | +0.29% | 10.76x |
| 12 | HBAR/USD | 37.351 | 0.05148 | +0.21% | 3.76x |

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

- Persisted scans: 2682; predictions: 24296; observations: 1626038.
- Matured sampled outcomes across 1/6/24/48h: 65735; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 274 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46810227368 · **Generation:** 2682 · **Legacy run:** 46810227368
**Main quote time:** 2026-12-02T04:33:12.378055+00:00 · **Legacy report time:** 2026-12-02T04:34:20.590885+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1671.48 | 71.46 | +0.10% | 2.18x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD | 0.0591643 | 69.14 | -0.01% | 2.04x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | BERA/USD | 0.0845 | 66.29 | +0.12% | 1.08x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 4 | TRX/USD ⭐ | 0.290776 | 65.62 | +0.29% | 10.76x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD | 399.79 | 64.70 | +0.58% | 0.40x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD ⭐ | 8.96762 | 63.15 | +0.19% | 1.47x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | TRUMP/USD | 0.8291 | 62.05 | -0.25% | 1.67x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD ⭐ | 60043.9 | 61.70 | +0.15% | 1.12x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 43.18 | 55.38 | -0.05% | 1.18x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 72.62 | 54.91 | +0.01% | 0.85x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 11 | PEAQ/USD | 0.02449 | 54.66 | +0.57% | 0.39x | MODERATE 52/100 | EXTREME 88/100 | Do nothing |
| 12 | HBAR/USD | 0.05148 | 53.42 | +0.21% | 3.76x | STRONG 82/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.29089 | 64.57 | +0.29% | 10.76x | 5257 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1671.58 | 64.09 | +0.10% | 2.18x | 46644 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 60069.4 | 61.60 | +0.15% | 1.12x | 154061 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD ⭐ | 8.96762 | 53.49 | +0.19% | 1.47x | 6670 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, TRX/USD, LINK/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
