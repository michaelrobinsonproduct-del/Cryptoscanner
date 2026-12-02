# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:58:23.649400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46968536159
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b93e97ae7f2aa7951e2dafdf2f5a019c7640fcb6 (atomic ledger/results publication)
**Ledger generation:** 2776 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3387 | 115.693 | 94.534 | +6.05% | +1.23% | 4.37x | 5.7 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1239 | 96.758 | 72.018 | +7.09% | +1.95% | 14.74x | 8.1 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00913 | 86.159 | 80.383 | +5.92% | -0.11% | 1.63x | 11.0 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TAO/USD | 185.7182 | 79.175 | 63.037 | +2.25% | +0.23% | 3.56x | 6.8 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SPACE/USD | 0.006435 | 75.784 | 57.963 | +5.18% | +0.56% | 3.58x | 20.2 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02604 | 74.388 | 57.645 | +4.12% | +0.35% | 3.22x | 42.3 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | XMR/USD | 390.25 | 74.386 | 58.623 | +0.54% | +0.33% | 2.41x | 0.3 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.6739 | 72.634 | 57.264 | +0.99% | +0.07% | 5.58x | 3.0 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1672.35 | 65.920 | 59.478 | +0.64% | -0.04% | 1.66x | 0.1 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PNUT/USD | 0.02941 | 62.128 | 68.436 | +6.33% | -0.61% | 0.67x | 13.6 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.291156 | 60.193 | 45.711 | +1.00% | -0.10% | 16.16x | 0.0 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0589122 | 51.207 | 48.748 | +0.39% | -0.17% | 1.33x | 0.1 | 2026-12-02T20:58:16.763460+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 94.534 | 3.3387 | +1.23% | 4.37x |
| 2 | MON/USD | 80.383 | 0.00913 | -0.11% | 1.63x |
| 3 | PONS/USD | 72.018 | 0.1239 | +1.95% | 14.74x |
| 4 | PNUT/USD | 68.436 | 0.02941 | -0.61% | 0.67x |
| 5 | TAO/USD | 63.037 | 185.7182 | +0.23% | 3.56x |
| 6 | ETH/USD | 59.478 | 1672.35 | -0.04% | 1.66x |
| 7 | XMR/USD | 58.623 | 390.25 | +0.33% | 2.41x |
| 8 | SPACE/USD | 57.963 | 0.006435 | +0.56% | 3.58x |
| 9 | FIGHT/USD | 57.645 | 0.02604 | +0.35% | 3.22x |
| 10 | SUI/USD | 57.264 | 0.6739 | +0.07% | 5.58x |
| 11 | XDG/USD | 48.748 | 0.0589122 | -0.17% | 1.33x |
| 12 | TRX/USD | 45.711 | 0.291156 | -0.10% | 16.16x |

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

- Persisted scans: 2776; predictions: 25378; observations: 1683449.
- Matured sampled outcomes across 1/6/24/48h: 70148; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 345 (sampled only; not a success-rate estimate).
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

**Writer:** 46968536159 · **Generation:** 2776 · **Legacy run:** 46968536159
**Main quote time:** 2026-12-02T20:58:23.649400+00:00 · **Legacy report time:** 2026-12-02T20:59:25.631889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3387 | 115.69 | +1.23% | 4.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1239 | 96.76 | +1.95% | 14.74x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | MON/USD | 0.00913 | 86.16 | -0.11% | 1.63x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD ⭐ | 185.7182 | 79.18 | +0.23% | 3.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SPACE/USD ⭐ | 0.006435 | 75.78 | +0.56% | 3.58x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 6 | FIGHT/USD | 0.02604 | 74.39 | +0.35% | 3.22x | STRONG 77/100 | VERY_HIGH 77/100 | Watch |
| 7 | XMR/USD | 390.25 | 74.39 | +0.33% | 2.41x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.6739 | 72.63 | +0.07% | 5.58x | STRONG 91/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1672.35 | 65.92 | -0.04% | 1.66x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | PNUT/USD | 0.02941 | 62.13 | -0.61% | 0.67x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 11 | TRX/USD | 0.291156 | 60.19 | -0.10% | 16.16x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0589122 | 51.21 | -0.17% | 1.33x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3435 | 96.70 | +1.23% | 4.37x | 15935 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SPACE/USD ⭐ | 0.006459 | 80.77 | +0.56% | 3.58x | 6068 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1237 | 79.98 | +1.95% | 14.74x | 2100 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | SENT/USD | 0.026807 | 77.89 | +0.60% | 2.28x | 6847 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 5 | TAO/USD ⭐ | 185.4267 | 76.19 | +0.23% | 3.56x | 5315 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.6735 | 66.33 | +0.07% | 5.58x | 4442 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, PONS/USD, TAO/USD, SPACE/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
