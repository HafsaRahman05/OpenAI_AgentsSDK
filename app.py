import rich
import asyncio
from connection import config
from pydantic import BaseModel

from agents import (Agent, OutputGuardrailTripwireTriggered, Runner, 
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered, output_guardrail
)

     
airport_security_guard = Agent(
    name = "Airport Security Guard",
    instructions= """ 
        Your task is to check the passenger luggage.
        If passenger's luggage is more then 25KGs, gracefully stop them
    """,
    
)

@input_guardrail
async def security_guardrail(ctx, agent, input):
    result = await Runner.run(airport_security_guard, 
                              input, 
                              run_config=config
                              )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info= result.final_output,
        tripwire_triggered= True
    )

# Main agent
passenger_agent = Agent(
    name = 'Passenger',
    instructions="You are a passenger agent",
    input_guardrails=[security_guardrail]
)

async def main():
        
    try:
            result = await Runner.run(passenger_agent , 'My luggage weight is 30kgs', run_config=config)
            print("Passenger is onboarded")

    except InputGuardrailTripwireTriggered:
             print('Passenger cannot check-in')

        


if __name__ == "__main__":
    asyncio.run(main())