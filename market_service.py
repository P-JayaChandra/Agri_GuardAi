from database import get_db

class MarketService:
    """
    AgriGuard AI Market Price & Livelihood Intelligence Service
    Provides regional market price comparisons and farmer income optimization analytics.
    """

    @staticmethod
    def get_market_prices(crop_name="Rice"):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM market_prices 
            WHERE crop_name = ? 
            ORDER BY price_per_quintal DESC
        ''', (crop_name,))
        rows = cursor.fetchall()
        conn.close()

        markets = [dict(row) for row in rows]
        if not markets:
            # Fallback demo markets if database query is empty
            markets = [
                {"market_name": "Tenali", "distance_km": 45, "price_per_quintal": 2520, "trend": "+6%", "is_best": 1},
                {"market_name": "Vijayawada", "distance_km": 18, "price_per_quintal": 2450, "trend": "+4%", "is_best": 0},
                {"market_name": "Mangalagiri", "distance_km": 25, "price_per_quintal": 2410, "trend": "0%", "is_best": 0},
                {"market_name": "Guntur", "distance_km": 32, "price_per_quintal": 2380, "trend": "-2%", "is_best": 0}
            ]
        return markets

    @staticmethod
    def calculate_livelihood_delta(crop_name="Rice", produce_quintals=50, base_market_name="Vijayawada"):
        markets = MarketService.get_market_prices(crop_name)
        
        base_market = next((m for m in markets if m["market_name"].lower() == base_market_name.lower()), markets[0])
        best_market = max(markets, key=lambda x: x["price_per_quintal"])

        base_price = base_market["price_per_quintal"]
        best_price = best_market["price_per_quintal"]

        base_revenue = base_price * produce_quintals
        best_revenue = best_price * produce_quintals

        potential_extra = best_revenue - base_revenue
        price_diff_per_quintal = best_price - base_price

        return {
            "produce_quintals": produce_quintals,
            "base_market": base_market["market_name"],
            "base_price": base_price,
            "base_total": base_revenue,
            "best_market": best_market["market_name"],
            "best_price": best_price,
            "best_total": best_revenue,
            "price_diff_per_quintal": price_diff_per_quintal,
            "potential_extra_income": potential_extra,
            "disclaimer": "Actual farmer earnings may vary based on transport costs, loading/unloading fees, mandi commissions, moisture content, and crop quality grade."
        }

    @staticmethod
    def rank_markets_by_net_profit(
        crop_name="Rice",
        produce_quintals=50,
        transport_rate_per_km_quintal=2.5,
    ):
        """Rank regional mandis by net profit after subtracting transportation cost."""
        if produce_quintals <= 0:
            raise ValueError("produce_quintals must be positive")
        if transport_rate_per_km_quintal < 0:
            raise ValueError("transport_rate_per_km_quintal must be non-negative")

        markets = MarketService.get_market_prices(crop_name)
        ranked = []
        for m in markets:
            price = float(m.get("price_per_quintal", 0))
            dist = float(m.get("distance_km", 0))
            gross = round(price * produce_quintals, 2)
            transport = round(dist * transport_rate_per_km_quintal * produce_quintals, 2)
            net_profit = round(gross - transport, 2)
            ranked.append({
                "market_name": m.get("market_name", "Unknown"),
                "distance_km": dist,
                "price_per_quintal": price,
                "gross_revenue": gross,
                "transport_cost": transport,
                "net_profit": net_profit,
                "trend": m.get("trend", "0%"),
            })
        ranked.sort(key=lambda item: item["net_profit"], reverse=True)
        return ranked

    @staticmethod
    def analyze_price_volatility(prices):
        """Compute mean, spread, volatility %, and anomaly flag for historical prices."""
        if not prices:
            raise ValueError("prices must not be empty")
        mean_p = round(sum(prices) / len(prices), 2)
        min_p = min(prices)
        max_p = max(prices)
        spread = max_p - min_p
        volatility_pct = round((spread / mean_p) * 100.0, 2) if mean_p > 0 else 0.0
        return {
            "mean_price": mean_p,
            "min_price": min_p,
            "max_price": max_p,
            "volatility_pct": volatility_pct,
            "anomaly_detected": volatility_pct > 25.0,
        }
