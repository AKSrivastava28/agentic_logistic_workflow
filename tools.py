import json
import math
import os
from crewai.tools import tool


class LogisticsTools:

    @tool("city_coordinate_directory")
    def city_coordinate_directory(city_name: str) -> str:
        """Returns the Lat/Lon for major Indian cities. 
        Input: city_name (string) e.g. 'mumbai', 'kolkata', 'delhi'"""
        cities = {
            "allahabad": {"lat": 25.4358, "lon": 81.8463},
            "prayagraj": {"lat": 25.4358, "lon": 81.8463},
            "mumbai": {"lat": 19.0760, "lon": 72.8777},
            "bombay": {"lat": 19.0760, "lon": 72.8777},
            "pune": {"lat": 18.5204, "lon": 73.8567},
            "delhi": {"lat": 28.6139, "lon": 77.2090},
            "bangalore": {"lat": 12.9716, "lon": 77.5946},
            "bengaluru": {"lat": 12.9716, "lon": 77.5946},
            "chennai": {"lat": 13.0827, "lon": 80.2707},
            "kolkata": {"lat": 22.5726, "lon": 88.3639},
            "calcutta": {"lat": 22.5726, "lon": 88.3639},
            "hyderabad": {"lat": 17.3850, "lon": 78.4867},
            "nagpur": {"lat": 21.1458, "lon": 79.0882},
            "lucknow": {"lat": 26.8467, "lon": 80.9462},
            "ahmedabad": {"lat": 23.0225, "lon": 72.5714},
            "noida": {"lat": 28.5355, "lon": 77.3910},
            "gurugram": {"lat": 28.4595, "lon": 77.0266},
            "gurgaon": {"lat": 28.4595, "lon": 77.0266},
            "jaipur": {"lat": 26.9124, "lon": 75.7873},
            "surat": {"lat": 21.1702, "lon": 72.8311}
        }
        result = cities.get(city_name.strip().lower())
        if result:
            return json.dumps(result)
        return "City not found. Suggest picking the nearest major metro."

    @tool("find_best_hub_for_route")
    def find_best_hub_for_route(origin_lat: float, origin_lon: float, dest_lat: float, dest_lon: float) -> str:
        """Compares ALL Odwen hubs and returns the BEST one that minimizes total travel distance 
        (Origin->Hub + Hub->Destination). Also returns the runner-up hub for comparison.
        Input: origin_lat, origin_lon, dest_lat, dest_lon (all floats)
        Returns: JSON with best hub details, leg distances, and runner-up comparison."""
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            path = os.path.join(base_dir, 'data', 'warehouses.json')
            with open(path, 'r') as f:
                warehouses = json.load(f)

            def haversine(lat1, lon1, lat2, lon2):
                R = 6371.0
                phi1, phi2 = math.radians(lat1), math.radians(lat2)
                dphi = math.radians(lat2 - lat1)
                dlambda = math.radians(lon2 - lon1)
                a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
                return round(2 * R * math.asin(math.sqrt(a)), 2)

            results = []
            for hub in warehouses:
                h_lat = hub['coordinates']['lat']
                h_lon = hub['coordinates']['lon']
                leg1 = haversine(float(origin_lat), float(origin_lon), h_lat, h_lon)
                leg2 = haversine(h_lat, h_lon, float(dest_lat), float(dest_lon))
                total = round(leg1 + leg2, 2)
                results.append({
                    "hub_name": hub['name'],
                    "sector": hub['sector'],
                    "city": hub['city'],
                    "zone": hub['zone'],
                    "daily_rate_per_sqft": hub['daily_rate_per_sqft'],
                    "handling_cost_per_unit": hub['handling_cost_per_unit'],
                    "transport_rate_per_km": hub['transport_rate_per_km'],
                    "leg1_origin_to_hub_km": leg1,
                    "leg2_hub_to_dest_km": leg2,
                    "total_distance_km": total
                })

            results.sort(key=lambda x: x['total_distance_km'])
            
            output = {
                "best_hub": results[0],
                "runner_up_hub": results[1] if len(results) > 1 else None,
                "all_hubs_compared": len(results)
            }
            return json.dumps(output, indent=2)
        except Exception as e:
            return f"Error finding best hub: {str(e)}"