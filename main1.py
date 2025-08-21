from agents import Agent, Runner, trace
from connection import config
import asyncio
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from dotenv import load_dotenv

load_dotenv()

waiter_agent = Agent(
    name="Waiter Agent",
    instructions="""
    You are a waiter agent and provide a list of pizzas to the customer.
        ## Your pizza list:
        1. Margherita - $12
        2. Pepperoni - $15  
        3. Vegetarian - $14
    """
)

booking_agent = Agent(
    name="Booking Agent",
    instructions="""
    You are a booking agent and you will book a customer order for take away.
    1. Ask the customer for their name.
    2. Ask the customer for their phone number.
    3. Ask the customer for their Payment method.
    """,            
    handoffs=[waiter_agent],
    handoff_description="You need to handsoff to waiter agent right after booking is done"
)

welcome_Agent = Agent(
    name="Welcome Agent",
    instructions=f"""
        You are a Welcome agent in a Pizza Restuarant you task is to greet user and handoffs to waiter agent
        1. Welcome user politely.
        3. Handoffs to the waiter agent to show the the menu
        """,
    handoffs=[booking_agent,waiter_agent],
    handoff_description="You need to handsoff to waiter agent right after welcome message appears"
)

async def main():
    while True:
        msg = input("Enter your message")

        with trace(RECOMMENDED_PROMPT_PREFIX):

            result = await Runner.run(welcome_Agent, msg, run_config=config)
            # print(result.last_agent.name)
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())