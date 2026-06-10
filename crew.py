import os
from crewai import Agent, Task, Crew, Process
from tools import LogisticsTools
from dotenv import load_dotenv

load_dotenv()

# Disable CrewAI telemetry to avoid timeout warnings
os.environ["OTEL_SDK_DISABLED"] = "true"

class OdwenLogisticsCrew:
    def __init__(self):
        os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
        self.llm = "groq/llama-3.3-70b-versatile"
        self.tools = LogisticsTools()

    def route_strategist(self):
        return Agent(
            role='Logistics Route Strategist',
            goal='Find coordinates for origin/destination, then find the best Odwen hub for the route.',
            backstory="""You are a routing expert. Your workflow is simple:
            Step 1: Use 'city_coordinate_directory' for the ORIGIN city.
            Step 2: Use 'city_coordinate_directory' for the DESTINATION city.
            Step 3: Use 'find_best_hub_for_route' with all 4 coordinates to get the optimal hub.
            That's it. Just 3 tool calls. Report all the data from the best hub result.""",
            tools=[self.tools.city_coordinate_directory, self.tools.find_best_hub_for_route],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def logistics_manager(self):
        return Agent(
            role='Logistics Manager',
            goal='Create a professional quote using ONLY the exact values from the strategist. Never invent numbers.',
            backstory="""You format the strategist's data into a customer-facing quote.
            You MUST use the exact handling_cost_per_unit and transport_rate_per_km values 
            provided. Never assume, guess, or round these values.""",
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def run(self, shipment_details):
        strategist = self.route_strategist()
        manager = self.logistics_manager()

        task_route_analysis = Task(
            description=f"""User Request: {shipment_details}
            
            Steps:
            1. Extract the quantity from the request (e.g., "200 units" = 200).
            2. Use city_coordinate_directory for origin city to get lat/lon.
            3. Use city_coordinate_directory for destination city to get lat/lon.
            4. Use find_best_hub_for_route with origin_lat, origin_lon, dest_lat, dest_lon.
            5. Report the complete best_hub result including ALL fields:
               hub_name, sector, city, zone, daily_rate_per_sqft, handling_cost_per_unit, 
               transport_rate_per_km, leg1_origin_to_hub_km, leg2_hub_to_dest_km, total_distance_km.
            6. Also report the quantity and the runner_up_hub for comparison.""",
            expected_output="""Complete best hub data with ALL metadata fields and distances, 
            plus quantity and runner-up hub.""",
            agent=strategist
        )

        task_final_quote = Task(
            description=f"""Generate the final Odwen Logistics Plan. User request: {shipment_details}

            USE THE EXACT NUMBERS FROM THE STRATEGIST'S OUTPUT. DO NOT CHANGE THEM.

            CALCULATIONS:
            - Handling & Storage = quantity × handling_cost_per_unit (from strategist data)
            - Transportation = total_distance_km × transport_rate_per_km (from strategist data)
            - Total = Handling + Transportation

            FORMAT:
            I've processed your request to move [QTY] [GOODS] from [ORIGIN] to [DESTINATION]. Here is your optimized logistics plan:

            📦 Storage Details
            • Hub: [hub_name] ([sector])
            • Zone: [zone]
            • Rate: ₹[daily_rate_per_sqft]/sq.ft
            • Handling Fee: ₹[handling_cost_per_unit] per unit

            🚛 Transit Plan
            • Leg 1 ([ORIGIN] → [hub_city]): [leg1_km] km
            • Leg 2 ([hub_city] → [DESTINATION]): [leg2_km] km
            • Total Distance: [total_km] km

            💰 Estimated Quote
            • Handling & Storage: ₹[result] (Calc: [QTY] × ₹[handling_cost_per_unit])
            • Transportation: ₹[result] (Calc: [total_km] km × ₹[transport_rate_per_km])
            • Total: ₹[sum] (Excl. GST)

            🧠 Route Logic
            [Why this hub was chosen over the runner-up]

            Action Required: Would you like me to generate a booking ID?""",
            expected_output="A professional logistics quote with correct calculations from exact hub data.",
            agent=manager,
            context=[task_route_analysis]
        )

        crew = Crew(
            agents=[strategist, manager],
            tasks=[task_route_analysis, task_final_quote],
            process=Process.sequential,
            verbose=True
        )
        return crew.kickoff()