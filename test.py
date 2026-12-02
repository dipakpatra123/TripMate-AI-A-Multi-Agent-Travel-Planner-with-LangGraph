from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

# print(search_flights("Plan a 7 days Japan trip from New Delhi"))
# res = tavily_search("Best hotels in India")

# res = run_travel_agent("Plan a 7 days Japan trip from New Delhi")
# print(res)

user_input = input("Enter your travel query: ")
response = run_travel_agent(user_input = user_input, thread_id = "test_user")
print("/n FINAL RESPONSE: /n")
print(response["answer"])
