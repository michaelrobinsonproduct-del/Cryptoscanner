# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:42:53.195371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46780746649
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 073d611095cd50b149afe462b9ade1f3b21c87f2 (atomic ledger/results publication)
**Ledger generation:** 2659 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8338 | 58.190 | 52.263 | +1.24% | +1.12% | 1.03x | 22.8 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | XMR/USD | 389.27 | 55.481 | 50.559 | +0.28% | +0.32% | 1.33x | 12.9 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SKY/USD | 0.05094 | 50.738 | 32.784 | +0.32% | +0.59% | 2.75x | 9.8 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 4 | LTC/USD | 42.94 | 47.584 | 50.275 | +0.28% | +0.12% | 0.67x | 2.3 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DRV/USD | 0.42538 | 46.566 | 46.230 | +1.92% | +0.03% | 1.02x | 13.4 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | WLFI/USD | 0.01447 | 46.537 | 42.114 | +1.69% | +0.28% | 1.30x | 13.8 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.28909 | 40.117 | 47.921 | +0.28% | +0.02% | 0.21x | 1.0 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STRK/USD | 0.02745 | 31.308 | 34.145 | +0.81% | +0.22% | 0.61x | 7.3 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00094075 | 30.586 | 22.993 | +1.00% | +1.27% | 1.12x | 37.9 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | FLR/USD | 0.004879 | 26.849 | 26.615 | +0.29% | +0.14% | 0.95x | 14.4 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | LUNA/USD | 4.802e-05 | 21.303 | 24.079 | +1.07% | -0.37% | 0.91x | 29.3 | 2026-12-02T00:42:46.946453+00:00 | Not calibrated | WEAK 6/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 52.263 | 0.8338 | +1.12% | 1.03x |
| 2 | XMR/USD | 50.559 | 389.27 | +0.32% | 1.33x |
| 3 | LTC/USD | 50.275 | 42.94 | +0.12% | 0.67x |
| 4 | TRX/USD | 47.921 | 0.28909 | +0.02% | 0.21x |
| 5 | DRV/USD | 46.230 | 0.42538 | +0.03% | 1.02x |
| 6 | WLFI/USD | 42.114 | 0.01447 | +0.28% | 1.30x |
| 7 | STRK/USD | 34.145 | 0.02745 | +0.22% | 0.61x |
| 8 | SKY/USD | 32.784 | 0.05094 | +0.59% | 2.75x |
| 9 | FLR/USD | 26.615 | 0.004879 | +0.14% | 0.95x |
| 10 | LUNA/USD | 24.079 | 4.802e-05 | -0.37% | 0.91x |
| 11 | AKE/USD | 22.993 | 0.00094075 | +1.27% | 1.12x |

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

- Persisted scans: 2659; predictions: 24080; observations: 1611985.
- Matured sampled outcomes across 1/6/24/48h: 64854; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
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

**Writer:** 46780746649 · **Generation:** 2659 · **Legacy run:** 46780746649
**Main quote time:** 2026-12-02T00:42:53.195371+00:00 · **Legacy report time:** 2026-12-02T00:43:50.606345+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8338 | 58.19 | +1.12% | 1.03x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | XMR/USD ⭐ | 389.27 | 55.48 | +0.32% | 1.33x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD ⭐ | 0.05094 | 50.74 | +0.59% | 2.75x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 4 | LTC/USD | 42.94 | 47.58 | +0.12% | 0.67x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 5 | DRV/USD | 0.42538 | 46.57 | +0.03% | 1.02x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | WLFI/USD ⭐ | 0.01447 | 46.54 | +0.28% | 1.30x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.28909 | 40.12 | +0.02% | 0.21x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 8 | STRK/USD | 0.02745 | 31.31 | +0.22% | 0.61x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 9 | AKE/USD ⭐ | 0.00094075 | 30.59 | +1.27% | 1.12x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 10 | FLR/USD | 0.004879 | 26.85 | +0.14% | 0.95x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | LUNA/USD | 4.802e-05 | 21.30 | -0.37% | 0.91x | WEAK 6/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8337 | 55.21 | +1.12% | 1.03x | 14970 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 2 | WLFI/USD ⭐ | 0.01452 | 52.85 | +0.28% | 1.30x | 8347 | STRONG 71/100 | HIGH 67/100 | Watch |
| 3 | AKE/USD ⭐ | 0.00094755 | 50.10 | +1.27% | 1.12x | 6960 | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 4 | XMR/USD ⭐ | 389.27 | 43.81 | +0.32% | 1.33x | 10786 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | SKY/USD ⭐ | 0.05101 | 39.49 | +0.59% | 2.75x | 6211 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, XMR/USD, SKY/USD, WLFI/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
